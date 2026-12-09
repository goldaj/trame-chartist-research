"""D1-769: TRAIN age and amount separated on a common seasonal budget."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar import rangeswap_d1_766 as range_rule, returnload_d1_767 as return_rule
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="cac985484f58cd61aae203e557a99bec2242b671"
SEED=20261209

def cohort(a,b,m,seed):
    rng=np.random.default_rng(seed)
    old=[];recent=[];mix=[];coverage=[]
    for month in range(12):
        ia=np.flatnonzero(a&(m==month))
        ib=np.flatnonzero(b&(m==month))
        n=2*(min(len(ia),len(ib))//2)
        xa=rng.permutation(ia)[:n];xb=rng.permutation(ib)[:n]
        old.extend(xa);recent.extend(xb)
        mix.extend(xa[:n//2]);mix.extend(xb[:n//2])
        coverage.append(n)
    return {k:np.isin(np.arange(len(a)),v) for k,v in (("old",old),("recent",recent),("mix",mix))},coverage

def check():
    x=np.arange(80.).reshape(16,5)/100
    y=np.array([0,1]*8)
    a=np.arange(16)<8;b=~a
    m=np.array([0,0,0,0,1,1,1,1]*2)
    v,n=cohort(a,b,m,SEED)
    assert n[:2]==[4,4] and n[2:]==[0]*10
    assert (v["mix"]&a).sum()==(v["mix"]&b).sum()==4
    np.testing.assert_allclose(fit(x,y,a,np.arange(16)),
      fit(np.r_[x,x],np.r_[y,y],np.r_[a,a],np.arange(16)),atol=1e-14)
    range_rule.check();return_rule.check()

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    month=ts.astype("datetime64[s]").astype("datetime64[M]").astype(int)%12
    embargo=stamp("2017-01-01")-20*tr.DAY
    panels={};predout={}
    for name,rule in (("returnload",return_rule),("rangeswap",range_rule)):
        glyph,v=rule.forms(mt,mx,end,1)
        rounded,v5=rule.forms(mt,mx,end,5)
        x=glyph["full"];good=oo&v&v5&(x[:,0]>0);use=good[ii]
        recent=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
        distant=(ts<stamp("2015-01-01"))&good
        pp={"base":q.copy()};draws={}
        for seed in range(SEED,SEED+32):
            ms,n=cohort(distant,recent,month,seed)
            assert len({int(m.sum()) for m in ms.values()})==1 and sum(n)>60
            for key,mask in ms.items():
                draws.setdefault(key,[]).append(fit(x,yy,mask,ii[use]))
        for key,z in draws.items():
            pp[key]=q.copy();pp[key][use]=np.clip(q[use]+.5*np.mean(z,axis=0),0,1)
        for key,mask in (("all_recent",recent),("all_long",recent|distant)):
            pp[key]=q.copy();pp[key][use]=np.clip(q[use]+.5*fit(x,yy,mask,ii[use]),0,1)
        pp["cross"]=pp.pop("mix")
        panels[name]=dict(matched_per_month=n,n_matched=sum(n),n_recent=int(recent.sum()),
          n_old=int(distant.sum()),n_closed=int(use.sum()),results=summary(t,y,p,pp))
        predout.update({name+"_"+k:v for k,v in pp.items()})
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      grammar_sha256={k:sha256(Path(m.__file__).read_bytes()).hexdigest() for k,m in (("rangeswap",range_rule),("returnload",return_rule))},
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,seed=SEED,draws=32,panels=panels)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**predout)
if __name__=="__main__":
    run(Path(sys.argv[1]))
