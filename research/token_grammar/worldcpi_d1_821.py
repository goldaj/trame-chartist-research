"""D1-821: original U.S. CPI publications as an asynchronous world-token block."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as gold, triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import fit
from research.s3r_exotic.ethphase_source import MONTHS,load_month
PROTOCOL="f2f52878870e7e41c11f728f75dcba6baacb31c7"


from research.token_grammar.worldstate_h1_904 import terms,relation,rows,check

from research.s3r_exotic.cpiletter_h1_226 import source as cpi_source, PIN as CPI_PIN


def macro(where,t,v):
    j=np.searchsorted(t,where,side="right")-1
    k=np.maximum(j,0);a=where-t[k]
    ok=(j>=0)&(a>=0)&(a<=35*tr.DAY)
    z=np.c_[v[k,1],v[k,0],a/(35*tr.DAY),a<2*tr.DAY,np.sign(v[k,2])]
    z[~ok]=0
    return z,ok,k


def check_macro():
    t=np.arange(20)*30*tr.DAY
    x=np.arange(60.).reshape(-1,3)
    boundaries=np.array([t[7]-1,t[7],t[8],t[-1]+36*tr.DAY])
    z,ok,k=macro(boundaries,t,x)
    assert k.tolist()==[6,7,8,19] and ok.tolist()==[True,True,True,False]
    x[-4:]*=-10
    q,_ok,_=macro(boundaries,t,x)
    np.testing.assert_array_equal(q[:3],z[:3])


def run(out):
    check();check_macro();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);bv=hx[:,4]>0
    epins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    eb={}
    for m in MONTHS:
        meta,vals=load_month(Path("ethphase_sources"),m,False)
        assert meta["sha256"]==epins[m] and not (eb.keys()&vals.keys())
        eb.update(vals)
    gb,gpins,invalid,zeros,size=gold.load(Path("gold803/source"))
    grid=t[:,None]-2*tr.DAY-np.arange(6,-1,-1)*tr.DAY
    def make(h,z,lag=0):
        arr,valid,age=gold.on_grid(grid-lag,h,z,0)
        m=terms(arr);a=valid.all(1);m[~a]=0
        return m,a
    b,bok=make(ht[bv],hx[bv,3])
    e,eok=make(*rows(eb));e1,e1ok=make(*rows(eb),7*tr.DAY)
    g,gok=make(*rows(gb));g1,g1ok=make(*rows(gb),7*tr.DAY)
    cut=np.datetime64("2021-04-01","s").astype(int)
    pub,v=cpi_source(Path("printtime_sources/cpi-headline-2017-2021.json"))
    origin=grid[:,-1]
    m,mok,mseq=macro(origin,pub,v)
    common=bok&eok&e1ok&gok&g1ok&mok
    three=np.c_[b,e,g,relation(b,e),relation(b,g),relation(e,g)]
    directions=np.stack([x[:,4] for x in (b,e,g)],1)
    def ix(m,lag):
        sign=m[:,4] if lag else np.sign(m[:,1])
        q=directions*sign[:,None]
        return np.c_[q,q*m[:,3,None]]
    frames=dict(three=three,macro=m,add=np.c_[three,m],
        cross=np.c_[three,m,ix(m,False)],lag=np.c_[three,m,ix(m,True)],
        age=np.c_[three,m[:,[2,3]]])
    train=common&(t<cut-20*tr.DAY)
    ev=common&(t>=cut)
    matched=pooled=None
    pp={"base":q.copy()}
    editions=int(len(np.unique(mseq[train])))
    if train.sum()>=90 and editions>=6 and ev.any():
        assert t[train].max()<origin[ev].min()
        for k,r in frames.items():
            pp[k]=q.copy();pp[k][ev]=np.clip(q[ev]+.5*fit(r,y,train,np.flatnonzero(ev)),0,1)
        pooled=summary(t,y,p,pp)
        matched=summary(t[ev],y[ev],p[ev],{k:v[ev] for k,v in pp.items()})
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,ethbtc_pins=epins,paxg_pins=gpins,cpi_source_sha256=CPI_PIN,
      paxg_zero_volume_exclusion=zeros,paxg_invalid_exclusion=invalid,paxg_source_bytes=size,
      training=int(train.sum()),eval=int(ev.sum()),train_cpi_editions=editions,
      eval_cpi_editions=len(np.unique(mseq[ev])),matched=matched,pooled=pooled,
      cpi_age_quantiles_days=(np.quantile(m[ev,2],[0,.5,.95,1])*35).tolist() if ev.any() else [],
      eval_announcement_dates=int(m[ev,3].sum()),train_announcement_dates=int(m[train,3].sum()))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=ev,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
