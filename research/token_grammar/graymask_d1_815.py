"""D1-815: replay fixed GRAYCHORD with superposed historical interruption masks."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.graychord_d1_814 import fields,glyph,check as check_base

PROTOCOL="df9a1144d8cedcdfb32b86c6edcc9c7e1b986e58"


def overlay(w,m):
    return np.where(m,-1,w)


def check():
    check_base()
    w=np.array([[0,1,2,3,0,2,-1]])
    m=np.array([[0,0,1,0,0,0,0]],bool)
    z=overlay(w,m)
    assert z[0,2]==z[0,6]==-1 and glyph(w,np.ones(w.shape),1)["full"][0,0]
    assert not glyph(z,np.ones(w.shape),1)["full"].any()


def emit(w,a,step):
    x=glyph(w,a,step)["full"].reshape(-1,6,8)
    c=x[:,:,0]>0
    j=c.argmax(1);b=c.any(1)
    minute=x[np.arange(len(x)),j,1]*360+j*60
    return b,minute,c


def desc(b,minute,act):
    return dict(n=len(b),closed=int(b.sum()),act_count=int(act.sum()),
                mean_min=float(minute[b].mean()) if b.any() else None,
                rate=float(b.mean()))


def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    mt,mx=read("M1",f,60)
    stamp=lambda a:int(np.datetime64(a,"s").astype(int))
    ts=np.arange(stamp("2013-01-01"),stamp("2022-01-01"),tr.DAY)
    window_end=ts-2*tr.DAY
    times=window_end[:,None]-60*np.arange(359,-1,-1)
    ix=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    bars=mx[ix]
    ok=(mt[ix]==times).all(1)&np.isfinite(bars).all((1,2))
    ts=ts[ok];bars=bars[ok]
    code,amp=fields(bars,1);code5,amp5=fields(bars,5)
    nontrade=(bars[:,:,4]<=0).reshape(code.shape)
    geom=(~nontrade)&(code<0)
    assert np.array_equal(nontrade|geom,code<0)
    eras={"old":(stamp("2013-01-01"),stamp("2015-01-01")),
          "recent_train":(stamp("2015-01-01"),stamp("2017-01-01")-20*tr.DAY),
          "prior_monitor":(stamp("2017-01-01"),stamp("2021-01-01")-20*tr.DAY),
          "hosts":(stamp("2021-01-01"),stamp("2022-01-01")),
          "all_train":(stamp("2013-01-01"),stamp("2017-01-01")-20*tr.DAY),
          "global_monitor":(stamp("2017-01-01"),stamp("2022-01-01"))}
    dates={k:np.flatnonzero((ts>=a)&(ts<b)) for k,(a,b) in eras.items()}
    blocks=lambda d: (6*d[:,None]+np.arange(6)).reshape(-1)
    n0,t0,a0=emit(code,amp,1)
    n5,t5,a5=emit(code5,amp5,5)
    natural={}
    for k,d in dates.items():
        w=blocks(d)
        natural[k]=dict(M1=desc(n0[d],t0[d],a0[d]),M5=desc(n5[d],t5[d],a5[d]),
                        nontrade=float(nontrade[w].mean()),geometry=float(geom[w].mean()))
    host=dates["hosts"];h=blocks(host)
    counter={}
    for j,k in enumerate(("old","recent_train","prior_monitor")):
        d=dates[k];assert ts[d].max()<ts[host].min()-2*tr.DAY
        counter[k]=[]
        for seed in range(20261209,20261213):
            pick=np.random.default_rng(seed).choice(d,len(host))
            m=blocks(pick)
            ans=dict(seed=seed,distinct_donor_days=int(len(np.unique(pick))))
            for name,mask in (("nontrade",nontrade[m]),("geometry",geom[m]),("union",nontrade[m]|geom[m])):
                b,t,a=emit(overlay(code[h],mask),amp[h],1)
                ans[name]=dict(**desc(b,t,a),mask_share=float(mask.mean()),
                    extra_interruptions=float((mask&(code[h]>=0)).mean()),
                    suppression=int((n0[host]&~b).sum()),creation=int((~n0[host]&b).sum()))
            counter[k].append(ans)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,minute_pins=pins,
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        source_grammar_sha256=sha256(Path("research/token_grammar/graychord_d1_814.py").read_bytes()).hexdigest(),
        natural=natural,replays=counter,total_eligible=int(len(ts))),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))
