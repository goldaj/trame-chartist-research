"""H1-867: different lags for DOUBLEMANDATE and matched closures."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar import doublemandate_h1_857 as d
PROTOCOL="8b4ee47263aa2eecd7d784519aa255d4c65edb8e"
LAGS={"cross":1,"minus10":10,"minus120":120}

def tokens(t,x,end):
    n=len(end); mat=np.zeros((n,6));ok=np.zeros(n,bool)
    for a in range(0,n,750):
        s=slice(a,a+750)
        times=end[s,None]-60*np.arange(59,-1,-1)
        ix=np.minimum(np.searchsorted(t,times),len(t)-1)
        ok[s]=(t[ix]==times).all(1)
        p,v=d.fields(x[ix],1)
        mat[s]=d.glyph(p,v,1)
    return mat,ok


def run(out):
    d.check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    origin=ts-tr.H1
    mat={};closed={};verified={}
    for k,j in LAGS.items():
        end=origin-j*60
        assert np.all(end<origin)
        mat[k],valid=tokens(mt,mx,end)
        verified[k]=valid&oo
        closed[k]=verified[k]&(mat[k][:,0]>0)
    common=np.logical_and.reduce(list(closed.values()))
    c=common[ii]
    past=ts<stamp("2017-01-01")-20*tr.H1
    short=past&(ts>=stamp("2015-01-01"))
    scores={};pairs={}
    arrays={}
    for label,train in (("short",short),("long",past)):
        pp={"base":q.copy()}
        for k,x in mat.items():
            dest=pp[k]=q.copy()
            dest[c]=np.clip(q[c]+.5*fit(x,yy,train&common,ii[c]),0,1)
        each={"base":q.copy()}
        for k,x in mat.items():
            dest=each[k]=q.copy()
            ck=closed[k][ii]
            dest[ck]=np.clip(q[ck]+.5*fit(x,yy,train&closed[k],ii[ck]),0,1)
        scores[label]=dict(train=int((train&common).sum()),
            matched=summary(t[c],y[c],p[c],{k:v[c] for k,v in pp.items()}),pooled=summary(t,y,p,pp),full_support=summary(t,y,p,each))
        arrays.update({label+"_"+k:v for k,v in pp.items()})
        arrays.update({label+"_own_"+k:v for k,v in each.items()})
        g=(pp["cross"]>p)==y;h=(pp["minus120"]>p)==y
        pairs[label]=dict(repairs=int((g&~h).sum()),degrades=int((~g&h).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      grammar_sha256=sha256(Path(d.__file__).read_bytes()).hexdigest(),minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_monitor=int(c.sum()),
      descriptive={k:dict(exact=int(verified[k][ii].sum()),closed=int(closed[k][ii].sum())) for k in LAGS},
      repairs=pairs,scores=scores)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=c,**arrays)
if __name__=="__main__":
    run(Path(sys.argv[1]))
