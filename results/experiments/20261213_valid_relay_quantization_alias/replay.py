from hashlib import sha256
from pathlib import Path
import math,json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.s3r_exotic.binance_full import MONTHS,load_month
H=3600
def read_relay(a,b,mode):
 old=None
 for i,(x,y) in enumerate(zip(a,b),1):
    d=int(x>y)-int(x<y);c=int(x+y>0)-int(x+y<0)
    if not d:continue
    if old and old[0]!=d and (mode=='leader' or (c and c==(old[1] if mode=='hold' else -old[1]))):return i
    old=(d,c)
 return 0
def main():
 assert read_relay([1,0],[0,1],'hold')==2 and read_relay([1,-1,0],[0,0,-1],'hold')==3
 base=Path('exotic54/private_predictions.npz')
 assert sha256(base.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
 with np.load(base,allow_pickle=False) as g:t=g['t']
 assert len(t)==43800 and np.max(t)<tr.END and np.sum(np.diff(t)!=H)==1
 pins=json.loads(Path("exotic629/a/metrics.json").read_text())["binance_sources"]
 folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
 ht,hx=read("H1",folder,tr.H1);bh=dict(zip(ht,hx[:,3]));bb={}
 for month in MONTHS:
    info,v=load_month(Path("crossvenue02"),month,False);assert info==pins[month]
    assert not bb.keys()&v.keys();bb.update(v)
 years=[];A=[];B=[]
 for c in t:
    end=int(c)-2*H;T=list(range(end-6*H,end+1,H))
    if not all(q in bh and q in bb for q in T):continue
    a=[bh[q] for q in T];b=[bb[q] for q in T]
    assert all(v>0 for v in a+b)
    A.append([10000*math.log(y/x) for x,y in zip(a,a[1:])]);B.append([10000*math.log(y/x) for x,y in zip(b,b[1:])])
    years.append(int(np.datetime64(int(c)-H,'s').astype('datetime64[Y]').astype(int))+1970)
 A,B,Y=np.array(A),np.array(B),np.array(years)
 assert len(Y)==37953
 def sign(a):return np.where(a>1e-9,1,np.where(a< -1e-9,-1,0))
 def first(u,v):
    D=sign(u-v);C=sign(u+v);L=np.zeros(len(u),dtype=int);S=L.copy();out=L.copy()
    for i,(d,c) in enumerate(zip(D.T,C.T),1):
       m=(out==0)&(d!=0)&(L==-d)&(c!=0)&(c==S)
       out[m]=i
       k=d!=0;L[k]=d[k];S[k]=c[k]
    return out
 assert first(np.array([[2,1],[2,-2]]),np.array([[1,2],[1,-1]])).tolist()==[2,0]
 aa,bb,bl=A[:,1:],B[:,1:],B[:,:-1]
 like=(sign(aa)==sign(bb))&(sign(aa)!=0)
 valid=like&(sign(aa-bb)!=0)
 Z={'continuous':first(aa,bb),'lag':first(aa,bl)}
 for band in (0,5):
    q=lambda x:np.where(x>band,1,np.where(x< -band,-1,0))
    Z[f'q{band}']=first(q(aa),q(bb))
 assert [int(np.sum(Z[k]>0)) for k in ('q0','q5')]==[0,1321]
 def summarize(k):
    z=Z['continuous'][k];h={}
    for name,q in Z.items():
       b=q[k];h[name]={'closes':int(np.sum(b>0)),'histogram_by_step':np.bincount(b,minlength=6).tolist(),'overlap_with_continuous':int(np.sum((z>0)&(b>0))),'different_first_closures':int(np.sum(z!=b))}
    return {'n':int(k.sum()),'same_nonzero_direction_events':int(like[k].sum()),'leader_defined_among_those':int(valid[k].sum()),'arms':h}
 print(json.dumps(dict(all=summarize(np.ones(len(Y),bool)),by_year={int(y):summarize(Y==y) for y in np.unique(Y)},bitstamp_sha=tr.SOURCE),indent=2))
if __name__=="__main__":main()