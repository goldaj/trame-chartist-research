"""H1-952 first deletion-resistant endpoint versus majority-order conflict."""
import json,sys
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

def score(x):
    n,w=x.shape
    time=np.zeros(n);plain=np.zeros(n)
    strength=np.zeros(n);oriented=np.zeros(n);last=np.zeros(n)
    stat=np.zeros(n);sg=np.zeros(n)
    votes=np.zeros(n);touch=np.zeros((n,w),int)
    for k in range(1,w):
        a=np.sign(x[:,[k]]-x[:,:k]).astype(int)
        touch[:,:k]+=a;touch[:,k]=a.sum(1);votes+=a.sum(1)
        if k<4:continue
        side=np.sign(x[:,k]-x[:,0])
        base_ok=(np.abs(x[:,k]-x[:,0])>=.001)&(side*votes<0)
        stable=base_ok&(side[:,None]*(votes[:,None]-touch[:,1:k])<0).all(1)
        new=(time==0)&stable;one=(plain==0)&base_ok
        time[new]=k+1;plain[one]=k+1
        strength[new]=votes[new]/(k*(k+1)/2);oriented[new]=side[new]
        stat[one]=votes[one]/(k*(k+1)/2);sg[one]=side[one]
    last=np.sign(x[:,-1]-x[:,0])
    return np.column_stack([time/w,oriented,strength]),np.column_stack([plain/w,sg,stat]),np.column_stack([np.ones(n),last,votes/((w-1)*w/2)])

def make(ts,rows,end):
    n=len(end); mat={k:np.zeros((n,3)) for k in ("veto","age","simple","fixed","permuted")};ok=np.zeros(n,bool)
    for i in range(0,n,2048):
        s=slice(i,i+2048)
        grid=end[s,None]-3600*np.arange(9,-1,-1)
        ix=np.minimum(np.searchsorted(ts,grid),len(ts)-1);p=rows[ix,3]
        ok[s]=(ts[ix]==grid).all(1)&np.isfinite(p).all(1)&(p>0).all(1)
        x=np.log(np.where(p>0,p,1.))
        z,one,fix=score(x);mat["veto"][s]=z
        z=z.copy();z[:,1:]=0;mat["age"][s]=z
        mat["simple"][s]=one;mat["fixed"][s]=fix
        mat["permuted"][s]=score(x[:,[0,2,4,6,8,1,3,5,7,9]])[0]
    return mat,ok

def check():
    a=.01*np.array([[0,5,4,3,2,1]])
    assert score(a[:,:5])[0][0,0]==0 and score(a)[0][0,0]==1
    assert score(np.c_[a,-10])[0][0,0]==6/7
    assert score(a)[1][0,0]==5/6
    from itertools import combinations
    r=np.random.default_rng(20261210).integers(0,20,(512,9))*.01
    for row,f in zip(r,score(r)[0],strict=True):
        hits=[]
        for k in range(4,len(row)):
            q=row[:k+1]; side=np.sign(q[-1]-q[0])
            ok=lambda v:side*sum(np.sign(b-a) for a,b in combinations(v,2))<0
            if abs(q[-1]-q[0])>=.001 and ok(q) and all(ok(np.delete(q,j)) for j in range(1,k)):
                hits.append(k+1)
        assert f[0]==(hits[0]/len(row) if hits else 0)

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete=make(ht,hx,ts-3*tr.H1);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.H1;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=int(mon.sum())
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("veto_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
