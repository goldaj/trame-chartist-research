"""H1-708: guarded switching only on comparable disagreements."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar.wickchoir import summary
from research.token_grammar import triscope as tr
PROTOCOL="2d8c9779f368158564e2ac254d2bfdd26f1b5c4d"
IDS=(702,704,705,706,707)
def count(mask,lo,hi):
    c=np.r_[0,np.cumsum(mask,dtype=np.int64)]
    return c[hi]-c[lo]
def interval(w,n,z):
    n=np.maximum(1,n);p=w/n
    return (p+z*z/(2*n)-z*np.sqrt(p*(1-p)/n+z*z/(4*n*n)))/(1+z*z/n)
def route(t,y,p,q,f,z,separate=True):
    side=q>p;high=abs(q-p)>.02
    hi=np.searchsorted(t,t-2*tr.H1)
    lo=np.searchsorted(t,t-722*tr.H1)
    frac=count(y,lo,hi)/np.maximum(1,hi-lo)
    ref=np.where(side,1-frac,frac)
    votes=f>p;best=np.zeros(len(t));selected=np.full(len(t),-1)
    for k,v in enumerate(votes):
        diff=v!=side
        for s in (False,True):
            for h in range(2 if separate else 1):
                cell=(side==s)&((high==h) if separate else True)
                n=count(diff&cell,lo,hi);w=count(diff&cell&(v==y),lo,hi)
                score=interval(w,n,z)-ref
                hit=diff&cell&(n>=20)&(score>best)
                selected[hit]=k;best[hit]=score[hit]
    ix=np.arange(len(t));pred=np.where(selected>=0,f[selected,ix],q)
    assert np.array_equal(pred>p,side^(selected>=0))
    return pred,selected
def check():
    t=np.arange(100)*tr.H1;y=np.zeros(100,bool);p=np.full(100,.5);q=np.full(100,.6);f=np.full((2,100),.4)
    a,u=route(t,y,p,q,f,0);assert np.all(u==-1)
    y[10::5]=True;f[:,10::5]=.6
    a,u=route(t,y,p,q,f,0);assert (u>=0).any()
    v=y.copy();v[90:]=~v[90:]
    b,w=route(t,v,p,q,f,0);np.testing.assert_equal(a[:93],b[:93])
    assert interval(9,10,1.6448536269514722)<interval(9,10,0)
def run(out):
    check();dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"));y=y.astype(bool)
    assert len(t)==43800 and t.max()<tr.END
    f=[];archives={}
    for i in IDS:
        path=Path(f"exotic{i}/a/private_predictions.npz")
        archives[i]=sha256(path.read_bytes()).hexdigest()
        with np.load(path,allow_pickle=False) as x:
            for k,v in (("t",t),("y",y),("prior",p),("base",q)):
                np.testing.assert_array_equal(x[k],v)
            f.append(x["cross"])
    f=np.stack(f);pred=dict(base=q);selections={}
    side=q>p;d=f>p;vote=((d!=side).sum(0)>=4)
    opp=d!=side
    pred["vote"]=np.where(vote,(f*opp).sum(0)/np.maximum(1,opp.sum(0)),q)
    assert np.array_equal(pred["vote"]>p,side^vote)
    for k,(z,separate) in dict(cross=(1.6448536269514722,True),raw=(0.,True),pooled_confidence=(1.6448536269514722,False)).items():
        pred[k],a=route(t,y,p,q,f,z,separate)
        selections[k]=dict(chosen={str(i):int((a==j).sum()) for j,i in enumerate(IDS)},
            confident=int(((a>=0)&(abs(q-p)>.02)).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      reference_sha256=ref,archives=archives, selections=selections,
      repairs_harms={k:[int(np.sum(((w>p)==y)&(side!=y))),int(np.sum(((w>p)!=y)&(side==y)))] for k,w in pred.items()},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
