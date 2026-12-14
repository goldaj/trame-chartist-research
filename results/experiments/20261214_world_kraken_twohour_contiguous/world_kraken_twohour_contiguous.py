from world_kraken_trades_posttrade_match import get,dt
from pathlib import Path
from decimal import Decimal as D
from hashlib import sha256
import copy,json,sys,time

LO=int(dt('2021-08-03T12:00:00Z').timestamp())
HI=LO+7200
YEAR_LO=int(dt('2021-01-01T00:00:00Z').timestamp())
YEAR_HI=int(dt('2022-01-01T00:00:00Z').timestamp())
N=24

def seed():
    return dict(v=1,lo=LO,hi=HI,cursor=LO*10**9-1,attempts=0,pages=0,last_id=None,
                last_hash=None,last_time=None,duplicates=0,distinct=0,timeouts=0,minutes={},status='running',http=[])
def save(path,q):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(q,separators=(',',':'))+'\n')
    tmp.replace(path)
def canonical(row):
    return sha256(json.dumps(row,default=str,separators=(',',':')).encode()).hexdigest()
def process(q,payload):
    result=payload['result'];rows=result['XXBTZUSD'];cursor=result['last']
    assert isinstance(cursor,str) and cursor.isdigit() and int(cursor)>q['cursor'] and 0<len(rows)<=1000
    assert all(len(r)==7 and YEAR_LO<=D(r[2])<YEAR_HI for r in rows)
    S=copy.deepcopy(q);time_seen=None
    for i,r in enumerate(rows):
        t=D(r[2]);ident=int(r[6]);finger=canonical(r);side=r[3]
        assert t>=LO and side in ('b','s') and (time_seen is None or t>=time_seen)
        time_seen=t
        if t>=HI:S['status']='complete';break
        if S['last_id'] is not None:
            if ident==S['last_id']:
                assert i==0 and finger==S['last_hash']
                S['duplicates']+=1;continue
            assert ident==S['last_id']+1 and t>=D(S['last_time'])
        m=str((int(t)-LO)//60)
        c=S['minutes'].setdefault(m,[0,0,'0','0'])
        k=int(side=='s');c[k]+=1;c[2+k]=str(D(c[2+k])+D(r[1]))
        S.update(last_id=ident,last_hash=finger,last_time=str(t));S['distinct']+=1
    S['cursor']=int(cursor);S['pages']+=1
    return S
def summary(q):
    dur=7200 if q['status']=='complete' else float(D(q['last_time'])-LO) if q['last_time'] else 0
    nfull=int(dur//60)
    return dict(attempts=q['attempts'],pages=q['pages'],status=q['status'],distinct=q['distinct'],duplicates=q['duplicates'],
                terminal_http=q['http'][-1:] or None,seconds_of_market_prefix=dur,
                elapsed_whole_minutes=nfull,nonempty_whole_minutes=sum(int(k)<nfull for k in q['minutes']))
def fixture():
    x=[100,'0.5',D(LO+1),'b','l','',5]
    y=[100,'0.25',D(LO+2),'s','l','',6]
    z=process(seed(),dict(result={'XXBTZUSD':[x],'last':str(LO*10**9+10)}))
    z=process(z,dict(result={'XXBTZUSD':[x,y],'last':str(LO*10**9+20)}))
    assert z['distinct']==2 and z['duplicates']==1 and z['minutes']['0']==[1,1,'0.5','0.25']
    try:process(z,dict(result={'XXBTZUSD':[[100,'0.75',D(LO+2),'s','l','',6]],'last':str(LO*10**9+30)}))
    except AssertionError:pass
    else:raise AssertionError('conflict admitted')
def run(path,allow_new):
    fixture()
    if not path.exists():
        if not allow_new:return dict(status='checkpoint_missing_no_restart')
        save(path,seed())
    q=json.loads(path.read_text())
    assert q['v']==1 and q['lo']==LO and q['hi']==HI and 0<=q['attempts']<=N
    for _ in range(2):
        if q['status']!='running':break
        if q['attempts']>=N:q['status']='budget_closed';save(path,q);break
        q['attempts']+=1;save(path,q)
        begin=time.monotonic()
        status,data=get('Trades',dict(pair='XXBTZUSD',since=q['cursor'],count=1000))
        q['http'].append(status)
        if status==0:
            q['timeouts']+=1
            q['status']='unavailable_closed' if q['timeouts']>1 else 'running'
            save(path,q);break
        if status!=200 or data.get('error'):
            q['status']='endpoint_closed';save(path,q);break
        try:q=process(q,data)
        except (AssertionError,KeyError,TypeError,ValueError,ArithmeticError):
            q['status']='integrity_closed';save(path,q);break
        if q['status']=='running' and q['attempts']==N:q['status']='budget_closed'
        save(path,q)
        if q['status']=='running':time.sleep(max(0.,1.05-(time.monotonic()-begin)))
    return summary(q)
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1]),'--init' in sys.argv[2:]),indent=2))
