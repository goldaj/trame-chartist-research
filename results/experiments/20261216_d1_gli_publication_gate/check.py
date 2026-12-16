from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
x,p,b=sys.argv[1:]
def run(file,sha):
 frozen=Path(file).read_bytes()
 assert sha1(f"blob {len(frozen)}\0".encode()+frozen).hexdigest()==sha
 s=frozen.decode().replace(' out={}',' capture(t,y,thr,test,avail,pred)\n  return\n out={}',1)
 # Put only the capture/return inside the parent main(), suppress its summary.
 s=s.replace('  return\n out={}',' return\n out={}',1)
 s=s.replace('"hour_features":hour_features}', '"hour_features":hour_features,"capture":capture}')
 got=[]
 def capture(t,y,th,test,av,pred):
  got.append((t,y,th,test,av,pred))
 sys.argv=[file,p,b]
 exec(compile(s,file,"exec"),{"__name__":"__main__","capture":capture})
 assert len(got)==1
 return got[0]
xx=run(x,"06b2f03655e1294c359f96c3c0720851aa746cfa")
t,y,th,test,av,P=xx
D=86400
assert np.all(t%D==0)
ed=np.array(["2019-12-08","2020-03-01","2020-04-27","2020-07-30","2020-10-26","2021-01-28","2021-04-27","2021-07-28","2021-10-27"],dtype="datetime64[D]")
signed=np.sign(np.diff([3.9,5.690,6,7,6,5,5,4,5],prepend=3.9)).astype(int)
delta=np.diff([3.9,5.690,6,7,6,5,5,4,5],prepend=3.9)
signed[np.abs(delta)<=.5]=0
obs=(t//D-1).astype("datetime64[D]")
j=np.searchsorted(ed+1,obs,side="right")-1
q=np.maximum(j,0)
day=(obs-ed[q]).astype(int)
gate=(j>0)&(day>=1)&(day<=3)&test&av
base=P["twin"]>th
expert=P["pressure"]>th
changed=gate&(base!=expert)
agree=((signed[q]==1)&expert)|((signed[q]==-1)&~expert)
opp=((signed[q]==-1)&expert)|((signed[q]==1)&~expert)
M=dict(calendar=changed,aligned=changed&agree,opposite=changed&opp,oracle=changed&(expert==y))
assert (M["aligned"]&M["opposite"]).sum()==0
assert np.all(obs[gate]>=ed[q[gate]]+1)
def summ(k):
 w=np.where(y[k],50/y[k].sum(),50/(~y[k]).sum())
 B0=base[k]==y[k]
 out=dict(n=int(k.sum()),twin=float(w@B0),opportunities=int((k&gate).sum()),events=int(len(np.unique(q[k&gate]))),
          disagreements=int((changed&k).sum()),arms={})
 for key,S in M.items():
  g=((base^S)==y)[k]; ch=S[k]
  out["arms"][key]=dict(ba=float(w@g),repair=int((ch&g).sum()),harm=int((ch&~g).sum()),n_events=int(len(np.unique(q[k&S]))))
 return out
out={}
for yr in (2020,2021):
 year=t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y")
 out[yr]=summ(test&av&year)
out["all"]=summ(test&av)
print(json.dumps(out,indent=2))
