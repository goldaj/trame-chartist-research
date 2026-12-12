import json
from hashlib import sha256
from secrets import token_bytes
from math import isfinite

DAY=86400
GENESIS='0'*64
COMMON={'origin','issued','model','inputs','status'}
REASONS={'source_missing','late','invalid'}
def hex64(s):
    return isinstance(s,str) and len(s)==64 and all(c in '0123456789abcdef' for c in s)
def canonical(v):
    return json.dumps(v,ensure_ascii=True,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def digest(record,nonce,previous,deadline):
    if not 0<=deadline<DAY or type(deadline) is not int:raise ValueError('deadline')
    if not hex64(previous) or not isinstance(nonce,bytes) or len(nonce)!=32:raise ValueError('chain or nonce')
    status=record.get('status')
    fields=COMMON|({'p_hex'} if status=='forecast' else {'reason'} if status=='missing' else set())
    if set(record)!=fields or status not in ('forecast','missing'):raise ValueError('fields')
    t,u=record['origin'],record['issued']
    if type(t) is not int or type(u) is not int or t%DAY or not t<=u<=t+deadline:raise ValueError('window')
    if not all(hex64(record[k]) for k in ('model','inputs')):raise ValueError('pins')
    if status=='forecast':
        p=float.fromhex(record['p_hex'])
        if not isfinite(p) or not 0<=p<=1 or p.hex()!=record['p_hex']:raise ValueError('probability')
    elif record['reason'] not in REASONS:raise ValueError('missing reason')
    inp=dict(schema='trame-prospective-commitment-v1',day=DAY,deadline=deadline,previous=previous,record=record)
    return sha256(b'TRAME\x00'+nonce+canonical(inp)).hexdigest()

def seal(records,deadline):
    prev=GENESIS;out=[];t=None
    for row in records:
        if t is not None and row['origin']!=t+DAY:raise ValueError('origin sequence')
        n=token_bytes(32)
        d=digest(row,n,prev,deadline)
        out.append((row.copy(),n,d))
        prev=d;t=row['origin']
    return out

def verify(bundle,deadline,anchor):
    prev=GENESIS;t=None
    for row,n,d in bundle:
        if t is not None and row['origin']!=t+DAY:raise ValueError('origin sequence')
        if digest(row,n,prev,deadline)!=d:raise ValueError('contents')
        prev=d;t=row['origin']
    if prev!=anchor:raise ValueError('anchor')
    return len(bundle)

def receipt(row,d,receipt_digest,received,deadline):
    # Caller must independently authenticate receipt provider, time, and digest.
    return d==receipt_digest and row['issued']<=received<=row['origin']+deadline

if __name__=='__main__':
    base=dict(origin=DAY,issued=DAY+4,model='a'*64,inputs='b'*64,status='forecast',p_hex=float(.6).hex())
    missing=dict(origin=2*DAY,issued=2*DAY+5,model='a'*64,inputs='c'*64,status='missing',reason='source_missing')
    next_=base|dict(origin=3*DAY,issued=3*DAY+11)
    rows=[base,missing,next_]
    bundle=seal(rows,15);end=bundle[-1][2]
    assert verify(bundle,15,end)==3
    r,n,e=bundle[0]
    assert digest(dict(reversed(list(r.items()))),n,GENESIS,15)==e
    assert receipt(r,e,e,DAY+8,15) and not receipt(r,e,e,DAY+16,15)
    assert not receipt(r,e,'f'*64,DAY+8,15)
    bad=[bundle[:1]+[(missing,b'!'+bundle[1][1][1:],bundle[1][2])]+bundle[2:],
         bundle[:1]+bundle[2:],bundle[:1]+bundle,
         bundle[:2],bundle[:2]+[(next_|dict(p_hex=float(.7).hex()),bundle[-1][1],end)],
         [(base|dict(label=True),n,e)]+bundle[1:],
         [(base|dict(issued=DAY+60),n,e)]+bundle[1:]]
    for x in bad:
        try:verify(x,15,end)
        except ValueError:pass
        else:raise AssertionError('tamper accepted')
    try:verify(bundle,16,end)
    except ValueError:pass
    else:raise AssertionError('deadline not committed')
    print(json.dumps(dict(records=3,tamper_cases=len(bad)+1,receipt_positive=1,receipt_negative=2)))
