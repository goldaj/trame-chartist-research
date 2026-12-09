"""H1-906: as-of confirmed block arrivals as a recoverable world-token field."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as gold, triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import fit
from research.s3r_exotic.ethphase_source import MONTHS,load_month
PROTOCOL="5c45c1f1b3ec96094407b1e92163025458ab74df"


from research.token_grammar.worldstate_h1_904 import terms,relation,rows,check
from research.token_grammar.arrivalspan_h1 import parse

PIN="92b0f7347fd67a95fe5bb7473534b1d7194ad509c21b6f51013cbf62ab7d5560"


def chain(grids,h,a):
    # a is observed arrival in epoch milliseconds, sorted by height.
    secure=a[6:]+tr.H1*1000
    j=np.searchsorted(secure,grids*1000,side="right")-1
    k=np.maximum(j,0)
    age=(grids*1000-secure[k])/(tr.H1*1000)
    left=k[:,0];right=k[:,-1]+6
    ok=(j>=0).all(1)&(grids[:,-1]*1000<=secure[-1])
    ok&=(h[right]-h[left]==right-left)&(age>=0).all(1)&(age<=3).all(1)
    counts=np.diff(k,axis=1)
    x=np.c_[terms(np.log1p(counts)),np.tanh(counts[:,-1]/6-1),age[:,-1]/3]
    x[~ok]=0
    return x,ok,counts


def check_chain():
    h=np.arange(2000)
    a=h*500*1000
    g=np.arange(10,18)[None,:]*tr.H1
    m,ok,c=chain(g,h,a)
    assert ok[0] and c.sum()==51
    q,v,d=chain(g,np.r_[h,h[-1]+1],np.r_[a,a[-1]+12_000])
    np.testing.assert_array_equal(q,m);np.testing.assert_array_equal(v,ok);np.testing.assert_array_equal(c,d)
    q,v,_=chain(g,np.r_[h[:85],h[85:]+1],a)
    assert not v[0] and not q.any()
    # Six successors at known receipt + one hour only.
    test=np.r_[g[0,:-1]+10,int(a[140]/1000)+tr.H1]
    g2=np.stack([test-1,test])
    _,v,c=chain(g2,h,a)
    assert v.all() and c[1,-1]==c[0,-1]+1


def run(out):
    check();check_chain();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);bv=hx[:,4]>0
    epins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    eb={}
    for m in MONTHS:
        meta,vals=load_month(Path("ethphase_sources"),m,False)
        assert meta["sha256"]==epins[m] and not (eb.keys()&vals.keys())
        eb.update(vals)
    raw=Path("exotic393/private/tape.csv").read_bytes()
    assert sha256(raw).hexdigest()==PIN
    book,amb=parse(raw);assert len(book)==72693 and not amb
    h=np.array(sorted(book));times=np.array([book[i] for i in h])
    assert np.all(np.diff(times)>=0)
    grid=t[:,None]-3*tr.H1-np.arange(6,-1,-1)*tr.H1
    def make(h,z,lag=0):
        arr,valid,age=gold.on_grid(grid-lag,h,z,0)
        m=terms(arr);a=valid.all(1);m[~a]=0
        return m,a
    b,bok=make(ht[bv],hx[bv,3])
    e,eok=make(*rows(eb));e1,e1ok=make(*rows(eb),tr.DAY)
    chain_grid=grid[:,-1,None]-np.arange(7,-1,-1)*tr.H1
    c,cok,n=chain(chain_grid,h,times)
    old,ook,_=chain(chain_grid-tr.DAY,h,times)
    two=np.c_[b,e];true=np.c_[two,relation(b,e)]
    core=np.c_[true,c]
    frames=dict(btc=b,two_add=two,two_rel=true,two_lag=np.c_[two,relation(b,e1)],chain=c,
                add=core,age=np.c_[true,c[:,[0,7]]],
                cross=np.c_[core,relation(b,c),relation(e,c)],
                lag=np.c_[core,relation(b,old),relation(e,old)])
    valid=bok&eok&e1ok&cok&ook
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    split=stamp("2020-07-01")
    train=valid&(t>=stamp("2020-01-01"))&(t<split-20*tr.H1)
    ev=valid&(t>=split)&(t<stamp("2020-12-01"))
    assert train.sum()>=720 and ev.any()
    assert t[train].max()<grid[ev,-1].min()
    pp={"base":q.copy()}
    for k,r in frames.items():
        pp[k]=q.copy();pp[k][ev]=np.clip(q[ev]+.5*fit(r,y,train,np.flatnonzero(ev)),0,1)
    cov=np.flatnonzero(ev)
    lo,hi=t[cov[[0,-1]]]
    iso=lambda a:str(np.datetime64(int(a),"s"))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,ethbtc_pins=epins,arrival_sha256=PIN,arrival_rows=len(h),
      training=int(train.sum()),eval=int(ev.sum()),first_eval_utc=iso(lo),last_eval_utc=iso(hi),
      closures_chain=int(c[ev,0].sum()),seven_hour_count_quantiles=np.quantile(n[ev].sum(1),[0,.5,1]).tolist(),
      age_minutes_quantiles=(np.quantile(c[ev,7],[0,.5,.95,1])*180).tolist(),
      pooled=summary(t,y,p,pp),matched=summary(t[ev],y[ev],p[ev],{k:v[ev] for k,v in pp.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=ev,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
