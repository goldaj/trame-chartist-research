"""Frozen ten-recent-grammar panel and causal year-by-year switching."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
PROTOCOL="dd1f66e62ffa1a7d2fe452a99465e1599a747bf7"
PANEL=(("PROJECTIVEHINGE888","a"),("DIAMONDSEAL891","a"),
       ("WINDINGCANCEL896","a"),("SWAPORIENTATION898","a"),
       ("AREARETURN900","first"),("WICKSTITCH902","first"),("INVERSEBREAK903","final"),
       ("TEMPOCROWN905","first"),("PARITYSNARL907","first"),("RANKCLASH910","first"))


def route(t,y,prior,pred,years):
    choice={};v=pred[0].copy()
    for yr in np.unique(years)[1:]:
        stamp=int(np.datetime64(f"{yr}-01-01","s").astype(int))
        prev=(years==yr-1)&(t<stamp-tr.DAY)
        ev=years==yr
        assert prev.any() and t[prev].max()<t[ev].min()
        score=[float(tr.ba(tr.confusion(y[prev],r[prev],prior[prev]).sum(0))) for r in pred]
        ix=int(np.argmax(score));v[ev]=pred[ix][ev]
        choice[str(yr)]=dict(index=ix,trained_n=int(prev.sum()),previous_ba=score[ix],
                             previous_cut_ba=score[0],evaluated_n=int(ev.sum()))
    return v,choice


def check():
    x=np.arange(12.).reshape(4,3);q=.95
    assert np.quantile(x.max(1),q)>=max(np.quantile(x,q,axis=0))
    t=np.array([int(np.datetime64(a,"s").astype(int)) for a in
        ("2017-01-03","2017-03-04","2017-12-31","2018-01-01","2018-05-01")])
    y=np.array([False,True,False,True,False]);p=np.full(5,.5);a=np.array([.1,.8,.2,.9,.2])
    b=np.array([.1,.8,.9,.1,.9]);yrs=np.array([2017]*3+[2018]*2)
    _,c=route(t,y,p,[a,b],yrs)
    assert c["2018"]["index"]==0 and c["2018"]["trained_n"]==2
    y[3:]=~y[3:]
    _,w=route(t,y,p,[a,b],yrs)
    assert c==w


def run(out):
    check();d,ref=tr.hourly(Path("."),54)
    t,y,p,q=[d[n] for n in ("t","y","prior","cut")]
    assert len(t)==43800 and t.max()<tr.END
    yr=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    names=["CUT"];pred=[q];pins={}
    for name,run_id in PANEL:
        x=Path("experiments-local")/name.lower()/run_id
        a=x/"private_predictions.npz"
        metrics=json.loads((x/"metrics.json").read_bytes());assert metrics["reference_sha256"]==ref
        with np.load(a,allow_pickle=False) as data:
            for k,v in (("t",t),("y",y),("prior",p),("base",q)):
                np.testing.assert_array_equal(data[k],v)
            r=data["cross"]
            s=data["adjustable"]
            np.testing.assert_array_equal(r[~s],q[~s]);assert np.isfinite(r).all()
        pins[name]=sha256(a.read_bytes()).hexdigest()
        names.append(name);pred.append(r)
    _,im=np.unique(tr.month(t),return_inverse=True)
    bs=np.random.default_rng(20261209).integers(im.max()+1,size=(5000,im.max()+1))
    v=np.stack([tr.confusion(y,r,p) for r in pred],1)
    bloc=np.stack([v[im==i].sum(0) for i in range(im.max()+1)])
    obs=tr.ba(bloc.sum(0));delta=obs[1:]-obs[0]
    beta=tr.ba(bloc[bs].sum(1));err=beta[:,1:]-beta[:,:1]-delta
    crit=float(np.quantile(err.max(1),.95))
    winner=int(delta.argmax()+1)
    loo={}
    for z in np.unique(yr):
        b=tr.ba(v[yr!=z].sum(0));dd=b[1:]-b[0]
        loo[str(z)]=dict(fixed_winner_delta=float(b[winner]-b[0]),
                         remaining_winner=names[int(dd.argmax()+1)],max_delta=float(dd.max()))
    w,path=route(t,y,p,pred,yr)
    for z,item in path.items():
        i=item.pop("index");item["arm"]=names[i]
        m=yr==int(z)
        scores=tr.ba(v[m].sum(0))
        item.update(realized_ba=float(scores[i]),cut_ba=float(scores[0]))
    sel=yr>=2018;st=summary(t[sel],y[sel],p[sel],dict(cross=w[sel],base=q[sel]))
    rows={n:dict(ba=float(obs[i]),paired_delta=float(delta[i-1]),
                 lower_simultaneous_95=float(delta[i-1]-crit),
                 direction_changes=int(np.sum((pred[i]>p)!=(q>p))))
          for i,n in enumerate(names) if i}
    report=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      prior_archive_sha256=pins,reference_sha256=ref,best_observed=names[winner],leave_one_year=loo,
      cut_ba=float(obs[0]),n=len(t),arms=rows,simultaneous_critical_margin=crit,
      distinct_decisions=len({np.packbits(r>p).tobytes() for r in pred[1:]}),
      realized_path=path,route=st)
    out.write_text(json.dumps(report,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))
