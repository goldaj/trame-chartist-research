from hashlib import sha256
from pathlib import Path
import math,json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.s3r_exotic.binance_full import MONTHS,load_month
from research.token_grammar.dualvenueday_d1 import closes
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
 base=Path('daily39/private_predictions.npz')
 assert sha256(base.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
 with np.load(base,allow_pickle=False) as g:t=g['t']
 assert len(t)==1826 and np.max(t)<tr.END and np.all(np.diff(t)==tr.DAY)
 pins=json.loads(Path("exotic629/a/metrics.json").read_text())["binance_sources"]
 folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
 ht,hx=read("H1",folder,tr.H1);bh=closes(dict(zip(ht,hx[:,3])));bb={}
 for month in MONTHS:
    info,v=load_month(Path("crossvenue02"),month,False);assert info==pins[month]
    assert not bb.keys()&v.keys();bb.update(v)
 bb=closes(bb)
 fx0=Path('d1-quote-direct/private.json').read_bytes()
 fxsha=sha256(fx0).hexdigest();assert fxsha=="aeb93ddebb0cc71a0dd6aa90c489ee722f03887a2afa4732997fcf387eeb52ed"
 F={z[0]//1000+tr.DAY:z[2] for z in json.loads(fx0)}
 assert max(F)<tr.END and len(F)==1097
 years=[];A=[];R=[];U=[];L=[];n2=0
 for c in t:
    end=int(c)-2*tr.DAY;T=list(range(end-5*tr.DAY,end+1,tr.DAY))
    if not all(q in bh and q in bb for q in T):continue
    n2+=1
    if not all(q in F and q-tr.DAY in F for q in T):continue
    a=[bh[q] for q in T];b=[bb[q] for q in T];fx=[F[q] for q in T];fx_lag=[F[q-tr.DAY] for q in T]
    def returns(a):return [10000*math.log(y/x) for x,y in zip(a,a[1:])]
    assert all(v>0 for v in a+b+fx+fx_lag)
    A.append(returns(a));R.append(returns(b));U.append(returns([x*y for x,y in zip(b,fx)]));L.append(returns([x*y for x,y in zip(b,fx_lag)]))
    years.append(int(np.datetime64(int(c)-tr.DAY,'s').astype('datetime64[Y]').astype(int))+1970)
 A,R,U,L,Y=np.array(A),np.array(R),np.array(U),np.array(L),np.array(years)
 result={}
 for band in (0,25):
    q=lambda x:np.where(x>band,1,np.where(x< -band,-1,0))
    V=np.array([[read_relay(a,r,'hold'),read_relay(a,u,'hold'),read_relay(a,l,'hold')] for a,r,u,l in zip(*(q(x) for x in (A,R,U,L)))])
    def measure(k):
       a=V[k,0];d={}
       for j,name in enumerate(('raw','converted','lag_fx')):
          b=V[k,j];d[name]={'closes':int(np.sum(b>0)),'histogram_by_step':np.bincount(b,minlength=6).tolist(),'overlap_with_raw':int(np.sum((a>0)&(b>0))),'different_first_closures':int(np.sum(a!=b))}
       return {'n':int(k.sum()),'arms':d}
    result[band]={'all':measure(np.ones(len(Y),bool)),'years':{int(y):measure(Y==y) for y in np.unique(Y)}}
 print(json.dumps(dict(twin_total=len(t),pair_available_before_fx=n2,source_sha=tr.SOURCE,fx_sha=fxsha,results=result),indent=2))
if __name__=="__main__":main()