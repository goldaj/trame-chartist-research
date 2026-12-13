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
 result={}
 for band in (0,5):
    aa,bb=((np.where(x>band,1,np.where(x< -band,-1,0))) for x in (A,B))
    V=np.array([[read_relay(a[1:],b[1:],'hold'),read_relay(a[1:],b[1:],'leader'),read_relay(a[1:],b[1:],'reverse'),read_relay(a[1:],b[:-1],'hold')] for a,b in zip(aa,bb)])
    def measure(k):
       a=V[k,0];d={}
       for j,name in enumerate(('sync','leader','reverse','lag')):
          b=V[k,j];d[name]={'closes':int(np.sum(b>0)),'histogram_by_step':np.bincount(b,minlength=6).tolist(),'overlap_with_sync':int(np.sum((a>0)&(b>0))),'different_first_closures':int(np.sum(a!=b))}
       return {'n':int(k.sum()),'arms':d}
    result[band]={'all':measure(np.ones(len(Y),bool)),'years':{int(y):measure(Y==y) for y in np.unique(Y)}}
 print(json.dumps(dict(cut_total=len(t),source_sha=tr.SOURCE,results=result),indent=2))
if __name__=="__main__":main()