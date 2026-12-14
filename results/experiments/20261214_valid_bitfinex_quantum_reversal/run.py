from pathlib import Path
from decimal import Decimal
from collections import defaultdict,Counter
from statistics import median
import datetime as dt, json,hashlib,sys
def sign(x):return (x>0)-(x<0)
def path(G,q,idx):
 C=[Decimal(0),Decimal(0)];t=[[],[]]
 for k,z in sorted(G.items()):
   for side in range(2):
    C[side]+=z[side+idx]
    while len(t[side])<20 and C[side]>=(len(t[side])+1)*q:t[side].append(k)
 pairs=[(max(x,y),min(x,y),sign(y-x)) for x,y in zip(*t)]
 old=last=0;event=None
 for P in pairs:
    new=P[-1]
    if new*old<0 and event is None:event=P
    if new:old=new;last=new
 return pairs,event,last
p=Path(sys.argv[1]);raw=(p/'manifest.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=="d8ac2a36b8461eb13fba2f866130d93af9b32f2e4007e9a24327e2e6f8bd3e3f"
m=json.loads(raw);assert len(m)==402
out=defaultdict(Counter);gaps=defaultdict(list)
for key,x in m.items():
 f=p/(key+'.json')
 if not f.exists():continue
 body=f.read_bytes();assert x['valid'] and hashlib.sha256(body).hexdigest()==x['sha256']
 o=dt.datetime.strptime(key,'%Y%m%dT%H').replace(tzinfo=dt.timezone.utc)
 assert o.year in (2019,2020,2021)
 start=int(o.timestamp()*1000)-17*60000
 G=defaultdict(lambda:[Decimal(0)]*4)
 for _,t,v,_ in json.loads(body,parse_float=Decimal):
    assert start<=t<start+720000
    i=int(v<0);G[t][i]+=abs(v);G[t][i+2]+=1
 _,cc,_=path(G,Decimal(1),2)
 for q in (Decimal('.1'),Decimal(1)):
    k=f'{o.year}:{q}';c=out[k]; c['raw']+=1
    pairs,event,last=path(G,q,0)
    c['ranks_total']+=len(pairs);c['at_least_two']+=len(pairs)>=2
    c['count_closes']+=cc is not None
    if event:
      close,early,S=event
      assert close>early
      c['closes']+=1;c['persist_terminal']+=last==S
      c['shared_count']+=cc is not None
      c['same_time_count']+=cc is not None and cc[0]==close
      c['opposite_count']+=cc is not None and cc[-1]!=S
      net=sum(z[0]-z[1] for t,z in G.items() if t<=close)
      c['net_opposite']+=sign(net)==-S
      c['net_equal']+=sign(net)==S
      c['net_zero']+=not net
      gaps[k].append(close-early)
assert sum(v['raw'] for k,v in out.items() if k.endswith(':0.1'))==300
res={}
for k,c in out.items():
 res[k]=dict(c,gap_median_ms=median(gaps[k]) if gaps[k] else None,gap_max_ms=max(gaps[k],default=None))
for q in ('0.1','1'):
 A=[k for k in out if k.endswith(':'+q)]
 t=Counter();dd=[]
 for k in A:t.update(out[k]);dd.extend(gaps[k])
 res['all:'+q]=dict(t,gap_median_ms=median(dd) if dd else None,gap_max_ms=max(dd,default=None))
print(json.dumps(res,indent=2))
