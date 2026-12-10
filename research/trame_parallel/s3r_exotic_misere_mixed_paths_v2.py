"""H1-1087: audit if misere witnesses admit both play parities."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1087-misere-mixed-paths-pre"
W=10
C=24
def cuts(z):
    n,w=z.shape
    # Legal forward jumps depend only on an observed prefix.
    edges=np.zeros((n,w,3),bool)
    for d in (1,2,3):
        q=z[:,:-d]^z[:,d:]
        edges[:,:-d,d-1]=(q==1)|(q==2)
    a=np.zeros(n,int);winner=np.zeros(n,int); simple=np.zeros(n,int);side=np.zeros(n,int)
    agreed=np.zeros(n,bool); mixed=np.zeros(n,int)
    for k in range(2,w+1):
        nv=np.zeros((n,k),bool);mv=np.ones((n,k),bool)
        pm=np.ones((n,k),np.uint8)
        for i in range(k-2,-1,-1):
            movable=np.zeros(n,bool); mw=np.zeros(n,bool); bits=np.zeros(n,np.uint8)
            for d in range(1,min(3,k-1-i)+1):
                e=edges[:,i,d-1];movable|=e
                nv[:,i]|=e&~nv[:,i+d];mw|=e&~mv[:,i+d]
                q=pm[:,i+d]; bits|=np.where(e,((q&1)<<1)|((q&2)>>1),0).astype(np.uint8)
            mv[:,i]=~movable|mw
            pm[:,i]=np.where(movable,bits,1)
        active=edges[:,0,:min(k-1,3)].any(1)
        dis=active&(nv[:,0]!=mv[:,0])
        b=dis&(simple==0)
        simple[b]=k;side[b]=np.where(nv[b,0],1,-1)
        b=dis&agreed&(a==0)
        a[b]=k;winner[b]=np.where(nv[b,0],1,-1)
        c=dis&agreed&(pm[:,0]==3)&(mixed==0)
        mixed[c]=k
        agreed|=active&~dis
    return a,mixed


def audit():
    size=4**W
    counts=np.zeros((W+1,W+1),np.int64)
    shifts=2*np.arange(W)
    for i in range(0,size,16384):
        z=((np.arange(i,i+16384)[:,None]>>shifts)&3).astype(np.int8)
        f,m=cuts(z)
        assert np.all((m==0)|((f>0)&(m>=f)))
        np.add.at(counts,(f,m),1)
    f=Path("input")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,_=tr.hourly(Path("."),54); t=dt["t"]; assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    grid=t[:,None]-3*tr.H1-tr.H1*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(ht,grid),len(ht)-1)
    o,c,v=[hx[j,k] for k in (0,3,4)]
    ok=(ht[j]==grid).all(1)&(o>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    ok&=np.isfinite(o).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    r=np.where(v[ok]>0,np.log(c[ok]/o[ok]),0.)
    x=(v[ok,C:]>np.median(v[ok,:C],axis=1)[:,None]).astype(np.int8)
    y=(r[:,C:]>np.median(r[:,:C],axis=1)[:,None]).astype(np.int8)
    f,m=cuts(2*x+y)
    out={"synthetic_total":size,"synthetic_joint":[[int(i),int(j),int(counts[i,j])] for i,j in zip(*np.nonzero(counts))],
         "monitor_origins":len(t),"monitor_valid":int(ok.sum()),"old_closes":int((f>0).sum()),
         "mixed_closes":int((m>0).sum()),"moved_closes":int(((m>0)&(m!=f)).sum()),"protocol":PROTOCOL,"source_sha256":tr.SOURCE}
    assert out["old_closes"]==4739
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":
    audit()
