"""H1-947: continuous prefix-impossibility boundaries."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.trame_parallel.gram_formcube_open import build
from research.trame_parallel.gram_formcube import stop

PROTOCOL="40adf1d507be12467b78d234384cf5d1dc09fda6f7dfab57a6e716609e3e7eab"

def parse(t,r,mode,tab):
    out=np.zeros((len(t),8));p="";last=-1; prev=-2*tr.H1
    for i,(h,c) in enumerate(zip(t,r,strict=True)):
        if h-prev!=tr.H1 or c<0:
            p="";last=-1
        prev=h
        if c<0:
            continue
        p+="ABC"[c]
        k=len(p)
        success=bool(stop(p))
        if mode=="full":
            done=success or not (tab[0][p] or tab[1][p])
        elif mode=="wait":
            done=success or k==12
        else:
            assert mode=="fixed"
            done=k==6
        if done:
            out[i]=[1,k/12,0,float(success),p.count("B")/k,(p.count("C")-p.count("A"))/k,
                     "ABC".index(p[0])-1,"ABC".index(p[-1])-1]
            last=i
            p=""
        elif last>=0:
            out[i]=out[last];out[i,2]=(i-last)/12
    return out

def make(t,x,end):
    i0=np.searchsorted(t,end[0]-24*tr.H1)
    t=t[i0:];x=x[i0:]
    z=np.divide(x[:,3],x[:,0],out=np.ones(len(x)),where=x[:,0]>0)
    r=np.where(z<.9988,0,np.where(z>1.0012,2,1))
    r[~(np.isfinite(x).all(1)&(x[:,0]>0))]=-1
    idx=np.minimum(np.searchsorted(t,end),len(t)-1)
    tab=build()
    s=np.array(["ABC".index(c) for c in "AAAABCBCACABAABBABBABABA"])
    g=np.arange(len(s))*tr.H1
    f=parse(g,s,"full",tab)
    np.testing.assert_array_equal(np.flatnonzero((f[:,0]>0)&(f[:,2]==0)),[2,11,23])
    np.testing.assert_array_equal(parse(g[:12],s[:12],"full",tab),f[:12])
    g[3:]+=2*tr.H1
    assert parse(g,s,"full",tab)[3,0]==0
    v={k:parse(t,r,k,tab)[idx] for k in ("full","wait","fixed")}
    duration=v["full"].copy(); duration[:,3:]=0
    type_=v["full"].copy(); type_[:,4:]=0
    v.update(duration=duration,type_only=type_)
    valid=(t[idx]==end)&(v["full"][:,0]>0)
    return v,valid

def run(out):
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    mat,complete=make(ht,hx,end)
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
        v=qx[ii[adj]]; e=v[:,2]==0
        desc[name]=dict(observed=len(v),emissions=int(e.sum()),successes=int((e&(v[:,3]>0)).sum()),
             mean_closed_age_h=float(v[:,2].mean()*12),mean_length_at_emission_h=float(v[e,1].mean()*12))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),diagnostics=desc,pooled=summary(t,y,p,pp))
    correct=(pp["cross"]>p)==y; refok=(q>p)==y
    result["decision_changes"]={"repairs":int((correct&~refok).sum()),"degradations":int((~correct&refok).sum())}
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
