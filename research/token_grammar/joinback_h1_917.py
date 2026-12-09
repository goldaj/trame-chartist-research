"""H1-917: all terminating rewrite paths reconverge after ambiguity."""
from functools import lru_cache
from itertools import product
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.halfplaneseal_h1_915 import fields

PROTOCOL="8e696ddd3634d4d38cc8c0452bb0af976e8b4991"
BASE={"00":"0","11":"1","22":"2","12":"0","21":"0"}
RULES=(dict(BASE,**{"01":"1","02":"2"}),dict(BASE,**{"10":"1","20":"2"}))

@lru_cache(None)
def forms(word,mirror=False):
    rules=RULES[mirror]
    children=[word[:i]+rules[pair]+word[i+2:]
        for i in range(len(word)-1) if (pair:=word[i:i+2]) in rules]
    return frozenset().union(*(forms(c,mirror) for c in children)) if children else frozenset([word])

def reduce(word,step,mode):
    first=number=0
    for j in range(1,len(word)+1):
        possible=forms(word[:j],mode=="mirror")
        n=len(possible)
        if n>1 and not first:
            first,number=j,n
        hit=(first==j and first>0) if mode=="ambiguous" else (j>=4 and 0<first<j and n==1)
        if hit:
            s=min(possible)
            return [1,j*step/30,first/6,number/6,len(s)/6]+[int(k)+1 for k in s]+[0]*(6-len(s))
    return [0]*11

def table(step,mode):
    return np.array([reduce("".join(w),step,mode) for w in product("012",repeat=6)],float)

def check():
    assert forms("121")==frozenset(["1","10"])
    assert forms("1210")==frozenset(["10"])
    a=reduce("1210",1,"full")
    assert a[:7]==[1,4/30,.5,2/6,2/6,2,1]
    assert not any(reduce("121",1,"full"))
    for s in ("11","22","01","20"):
        assert a==reduce("1210"+s,1,"full")
    assert reduce("121011",1,"ambiguous")[1]==3/30
    for word in map("".join,product("012",repeat=6)):
        assert {k[::-1] for k in forms(word[::-1])}==set(forms(word,True))

def lookup(x,step):
    b,w=fields(x,step).transpose(2,0,1)
    b,w=b[:,-6:],w[:,-6:]
    live=(abs(b)>abs(w)+1e-12)
    z=np.where(live,np.where(b>0,1,2),0)
    return z@(3**np.arange(5,-1,-1))

def make(t,x,end):
    n=len(end); mat={k:np.zeros((n,11)) for k in ("full","coarse","ambiguous","mirror")}
    tabs={k:table(5 if k=="coarse" else 1,"full" if k=="coarse" else k) for k in mat}
    ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(29,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        z=x[ix]
        ok[s]=(t[ix]==times).all(1)&np.isfinite(z).all((1,2))
        u=lookup(z,1)
        for k in ("full","ambiguous","mirror"):mat[k][s]=tabs[k][u]
        mat["coarse"][s]=tabs["coarse"][lookup(z,5)]
    return mat,ok

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    mat,complete=make(mt,mx,end)
    ok=oo&complete
    embargo=stamp("2017-01-01")-20*tr.H1
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&ok
    rich=(ts<embargo)&ok
    adj=ok[ii];pp={"base":q.copy()}
    assert rich.sum()>short.sum()>15000 and adj.any()
    for name,qx in mat.items():
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            closed=qx[:,0]>0;c=closed[ii]&adj
            pp[k]=q.copy()
            if c.any() and (train&closed).sum()>=40:pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,train&closed,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    desc={}
    for name,qx in mat.items():
        v=qx[ii[adj]]; hit=v[:,0]>0
        desc[name]=dict(closed=int(hit.sum()),median_min=float(np.median(v[hit,1])*30) if hit.any() else None,
                        median_first_ambiguity_fraction=float(np.median(v[hit,2])) if hit.any() else None,
                        train_closed_short=int((short&(qx[:,0]>0)).sum()),
                        train_closed_long=int((rich&(qx[:,0]>0)).sum()))
    primary=adj&(mat["full"][ii,0]>0)
    overlap=primary&(mat["coarse"][ii,0]>0)
    sub=lambda keep: summary(t[keep],y[keep],p[keep],{k:v[keep] for k,v in pp.items()}) if keep.sum()>=40 and np.unique(y[keep]).size==2 else None
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,
      shared_closed=sub(overlap),n_shared=int(overlap.sum()),primary_closed=sub(primary),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
