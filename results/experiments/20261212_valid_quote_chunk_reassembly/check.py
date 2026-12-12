from dataclasses import dataclass,replace
from hashlib import sha256
from random import Random
@dataclass(frozen=True)
class Piece:
    start:int
    stop:int
    status:int
    content_range:str
    body:bytes
    digest:str
def assemble(pieces,start,stop,total,expected=None):
    if not 0<=start<stop<=total or stop-start>32*1024**2:raise ValueError('bad interval')
    logical=bytearray();cursor=start
    for p in sorted(pieces,key=lambda p:p.start):
        if p.status!=206 or p.content_range!=f'bytes {p.start}-{p.stop-1}/{total}':
            raise ValueError('wrong provider range')
        if p.start!=cursor or not p.start<p.stop<=stop or len(p.body)!=p.stop-p.start:
            raise ValueError('invalid continuity or size')
        if sha256(p.body).hexdigest()!=p.digest:raise ValueError('piece changed since local verification')
        logical.extend(p.body);cursor=p.stop
    if cursor!=stop:raise ValueError('range incomplete')
    d=sha256(logical).hexdigest()
    if expected is not None and d!=expected:raise ValueError('logical range does not match expected')
    return bytes(logical),d
def fixture():
    x=bytes(range(160));start=64;stop=128;total=len(x)
    digest=sha256(x[start:stop]).hexdigest()
    def piece(a,b):
        body=x[a:b]
        return Piece(a,b,206,f'bytes {a}-{b-1}/{total}',body,sha256(body).hexdigest())
    parts=[piece(i,i+8) for i in range(start,stop,8)]
    accepted=0
    for seed in range(64):
        v=parts.copy();Random(seed).shuffle(v)
        assert assemble(v,start,stop,total,digest)==(x[start:stop],digest);accepted+=1
    assert assemble([piece(i,i+16) for i in range(start,stop,16)],start,stop,total,digest)==(x[start:stop],digest)
    first=parts[0];changed=bytes(reversed(first.body))
    failures=[
      ('200', [replace(first,status=200),*parts[1:]],digest),
      ('total', [replace(first,content_range='bytes 64-71/161'),*parts[1:]],digest),
      ('truncated', [replace(first,body=first.body[:-1]),*parts[1:]],digest),
      ('missing', parts[:4]+parts[5:],digest),
      ('overlap', [first,*parts],digest),
      ('mutated', [replace(first,body=changed),*parts[1:]],None),
      ('rehashed but not expected', [replace(first,body=changed,digest=sha256(changed).hexdigest()),*parts[1:]],digest),
    ]
    for name,p,d in failures:
        try:assemble(p,start,stop,total,d)
        except ValueError:pass
        else:raise AssertionError(name)
    print('accepted',accepted+1,'rejected',len(failures),'logical expected digest',digest)
if __name__=='__main__':fixture()
