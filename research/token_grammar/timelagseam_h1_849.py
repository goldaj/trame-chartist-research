"""Fixed H1 targets and grammar; age-of-information control."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.seamphase_h1_846 import tokens
from research.token_grammar.seamledger_h1_843 import check
PROTOCOL="17e43149185634d39f92c85ca8f900dc5a1cd9b4"
LAGS={"cross":1,"minus5":5,"minus30":30,"minus120":120}

def run(out):
    check();root=Path(".");f=root/"input"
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
        orig=pp["reference_grammar"]=q.copy()
        ck=closed["minus120"][ii]
        orig[ck]=np.clip(q[ck]+.5*fit(mat["minus120"],yy,train&closed["minus120"],ii[ck]),0,1)
        scores[label]=dict(train=int((train&common).sum()),
            matched=summary(t[c],y[c],p[c],{k:v[c] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
        arrays.update({label+"_"+k:v for k,v in pp.items()})
        g=(pp["cross"]>p)==y;h=(pp["minus120"]>p)==y
        pairs[label]=dict(repairs=int((g&~h).sum()),degrades=int((~g&h).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_monitor=int(c.sum()),
      descriptive={k:dict(exact=int(verified[k][ii].sum()),closed=int(closed[k][ii].sum())) for k in LAGS},
      repairs=pairs,scores=scores)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=c,**arrays)
if __name__=="__main__":
    run(Path(sys.argv[1]))
