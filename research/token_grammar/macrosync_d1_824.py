"""D1-824: availability and leakage audit of M2 and CPI blocks; no labels."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as gold, triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.worldcpihead_d1_822 import cpi_inputs,CPI_PIN
from research.s3r_exotic.ethphase_source import MONTHS,load_month
from research.token_grammar.worldstate_h1_904 import rows

PROTOCOL="3f05d8e082e2c3ac40326a65d887ad8e8e5045a3"
M2_PIN="ae36b1631930b8cb726d0c473e1374af77970b5ed50dd3c817d92fff97b609e7"


def time(x):
    return int(np.datetime64(x,"s").astype(int))


def asof(origin,t):
    j=np.searchsorted(t,origin,side="right")-1
    k=np.maximum(j,0);a=origin-t[k]
    return k,(j>=0)&(a>=0)&(a<=35*tr.DAY)


def check():
    t=np.array([5,12,16])*tr.DAY
    x=np.array([0,5,11,12])*tr.DAY
    j,ok=asof(x,t)
    assert j.tolist()==[0,0,0,1] and ok.tolist()==[False,True,True,True]
    np.testing.assert_equal(asof(x,t),asof(x,np.r_[t,25*tr.DAY]))
    assert not asof(70*tr.DAY,t)[1]


def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ts=np.arange(time("2021-01-01"),time("2022-01-01"),tr.DAY)
    o=ts-2*tr.DAY
    raw=Path("experiments-local/m2vintagepanel908/first.json").read_bytes()
    assert sha256(raw).hexdigest()==M2_PIN
    data=json.loads(raw)
    panel=list(data["rows"].values())
    assert len(panel)==11
    m=np.array([time(r["threshold_gate_utc"][:19]) for r in panel])
    faked=np.array([time(str(np.datetime64(r["reference_month"],"M")+1)) for r in panel])
    p=np.array([r["first_encoding"]["word"] for r in panel]);r=np.array([r["december_vintage"]["word"] for r in panel])
    ct,_=cpi_inputs(Path("printtime_sources/cpi-headline-2017-2021.json"))
    mi,mok=asof(o,m); ci,cok=asof(o,ct); ni,nok=asof(o,faked)
    ht,hx=read("H1",f,tr.H1);live=hx[:,4]>0
    epins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    eb={}
    for month in MONTHS:
        meta,vals=load_month(Path("ethphase_sources"),month,False)
        assert meta["sha256"]==epins[month] and not (eb.keys()&vals.keys())
        eb.update(vals)
    gb,gpins,_,_,_=gold.load(Path("gold803/source"))
    clocks=o[:,None]-np.arange(6,-1,-1)*tr.DAY
    exists=lambda t,x:gold.on_grid(clocks,t,x,0)[1].all(1)
    market=exists(ht[live],hx[live,3])&exists(*rows(eb))&exists(*rows(gb))
    common=mok&cok
    same=np.intersect1d(m,ct)
    actual=common&market
    trained=actual&(ts<time("2021-04-01")-20*tr.DAY)
    eval_=actual&(ts>=time("2021-04-01"))
    def scope(k):
        return dict(n=int(k.sum()),m2_editions=int(len(np.unique(mi[k]))),
            cpi_editions=int(len(np.unique(ci[k]))),
            edition_pairs=int(len(np.unique(np.c_[mi,ci][k],axis=0))))
    both=actual&nok
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      m2_metrics_sha256=M2_PIN,cpi_sha256=CPI_PIN,ethbtc_pins=epins,paxg_pins=gpins,
      n_calendar=len(ts),m2_days=int(mok.sum()),cpi_days=int(cok.sum()),market_days=int(market.sum()),
      macro_same_timestamp_matches=int(len(same)),only_macros=scope(common),joined_market=scope(actual),
      before_april_purged=scope(trained),april_later=scope(eval_),
      fake_early_m2_available_days=int((market&cok&nok&((~mok)|(faked[ni]<m[ni])&(m[ni]>o))).sum()),
      fake_m2_edition_changed_on_both=int(((mi!=ni)&both).sum()),
      fake_word_changed_on_both=int(((p[mi]!=p[ni])&both).sum()),
      dec_rewrite_word_changed_on_market=int(((p[mi]!=r[mi])&actual).sum()),
      all_available_then_overwritten_m2_days=int((both&(m[ni]>o)).sum()),fit=False)
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))
