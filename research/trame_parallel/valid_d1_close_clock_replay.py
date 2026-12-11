"""Re-run five clocks without changing H1 scripts or parameters."""
import importlib,sys,json
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar import triscope as tr

MODULES={
 "1191":"two_token_scheduled_bands_h1_1292",
 "1194":"deferred_lexicon_availability_h1_1295",
 "1195":"switch_revisit_escape_h1_1296",
 "1198":"learned_causal_cut_policy_h1_1299",
 "1199":"async_world_refresh_barrier_h1_1300",
}
OLD={"1191":.5325003107392698,"1194":.5143579643983304,"1195":.5355521927331661,"1198":.5367366222219004,"1199":.5286055107648531}
def utc(t,y):
    days=t[t%tr.DAY==0];g=days[:,None]-tr.H1*np.arange(23,-1,-1)
    j=np.minimum(np.searchsorted(t,g),len(t)-1)
    ok=(t[j]==g).all(1)&np.isfinite(y[j]).all((1,2))
    q=y[j[ok]]
    return days[ok],np.c_[q[:,0,0],q[:,:,1].max(1),q[:,:,2].min(1),q[:,-1,3],q[:,:,4].sum(1)]
def fixture(aggregate,phase):
    n=72;t=np.arange(n)*tr.H1
    # Value = close-hour index; unexpected future and previous hours are distinguishable.
    v=np.arange(n)+100
    a=np.c_[v,v,v,v,np.ones(n)]
    d,q=aggregate(t,a);close=d+phase
    assert close.tolist()==[24*tr.H1,48*tr.H1]
    assert q[:,0].tolist()==[101,125] and q[:,3].tolist()==[124,148] and (q[:,4]==24).all()
    g=t!=12*tr.H1
    dd,qq=aggregate(t[g],a[g])
    assert (dd+phase).tolist()==[48*tr.H1] and qq[:,3].tolist()==[148]
def run(out):
    out.mkdir(parents=True,exist_ok=True)
    pack={}
    for cycle,name in MODULES.items():
        mod=importlib.import_module("research.token_grammar."+name)
        source=sha256(Path(mod.__file__).read_bytes()).hexdigest()
        # The fifth script explicitly re-adds DAY to the clock in its internal run.
        phase=tr.DAY if cycle=="1199" else 0
        def corrected(t,y,phase=phase):
            d,q=utc(t,y)
            return d-phase,q
        fixture(corrected,phase)
        orig=mod.as_daily
        ot,ov=orig(np.arange(72)*tr.H1,np.c_[*[np.arange(72)+100]*4,np.ones(72)])
        assert np.any(ov[:,3]!=(ot//tr.H1+100))
        mod.as_daily=corrected
        sub=out/cycle
        mod.run(sub,"D1")
        j=json.loads((sub/"metrics.json").read_text())
        assert j["pooled"]["n"]==1826 and abs(j["pooled"]["scores"]["base"]["ba"]-.5452056249238236)<1e-12
        pack[cycle]=dict(original_sha256=source,previous_score_invalid=OLD[cycle],corrected=j)
    (out/"aggregate.json").write_text(json.dumps(pack,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":run(Path(sys.argv[1]))
