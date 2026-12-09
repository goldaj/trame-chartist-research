"""D1-840: announcing-day gate for next world token, no actual future mask."""
import json,sys
from hashlib import sha256
from pathlib import Path
from datetime import datetime
import numpy as np
from research.token_grammar.worldtoken_d1_839 import NAMES
from research.token_grammar.triscope import DAY
PROTOCOL="a30ad6b0058c029c4ce6abdb2a23ef0e71590939"
CPIPIN="5bf134a854a6708e62f48d0e8b379113c627b0ba6991ff70071a630f1d3b412e"

def epoch(s):
    return int(datetime.fromisoformat(s).timestamp())

def gates(target,table,shift=0):
    tf=target-2*DAY;af=target-3*DAY
    hit=np.zeros(len(target),bool)
    for x in table:
        receive=epoch(x["assumed_payload_gate"])+shift*DAY
        known=epoch(x["asof"])
        hit|=(known<=af)&(receive>af)&(receive<=tf)
    return hit

def check():
    t=np.array([5*DAY,6*DAY])
    base=[dict(asof="1970-01-03T22:00:00+00:00",assumed_payload_gate="1970-01-04T10:00:00+00:00")]
    assert gates(t,base).tolist()==[False,True]
    late=[dict(base[0],asof="1970-01-05T00:00:00+00:00")]
    assert not gates(t,late).any()

def run(out):
    check();f=Path("experiments-local/cpitimetable926/final_a.json")
    raw=f.read_bytes();assert sha256(raw).hexdigest()==CPIPIN
    doc=json.loads(raw)
    table=[r for r in doc["schedule"].values() if r["advance"]]+doc["manual_supplement"]
    assert len({r["assumed_payload_gate"] for r in table})==len(table)==10
    f=Path("experiments-local/worldtoken839/first")
    p=np.load(f/"private.npz")
    old=json.loads((f/"metrics.json").read_text())
    t=p["t"];y=p["CPI_mask"]
    shape=np.arange(len(t));all_=np.ones(len(t),bool)
    dec=[r for r in table if "2021-12-10" in r["assumed_payload_gate"]]
    known_sensitivity=~gates(t,dec)
    assert known_sensitivity.sum()==len(t)-1
    other_success=[];other_loss=[]
    masks={};res={}
    for n in NAMES:
        z=p[n+"_mask"];w=p[n+"_payload"];pm=p[n+"_conditional_mask"];pc=p[n+"_conditional_word"]
        if n=="CPI":continue
        other_success.append((pm.argmax(1)==z)&((z!=2)|(pc.argmax(1)==w)))
        other_loss.append(-np.log2(pm[shape,z])-(z==2)*np.log2(pc[shape,w]))
    b=p["CPI_conditional_mask"];payload=p["CPI_payload"];c=p["CPI_conditional_word"]
    for k,j in (("original",None),("scheduled",0),("early",-1),("late",1)):
        mask=np.zeros(len(t),bool) if j is None else gates(t,table,j)
        q=b.copy()
        q[mask]*=.2;q[mask,2]+=.8
        np.testing.assert_allclose(q.sum(1),1)
        masks[k]=q
        def score(v):
            pred=q.argmax(1);update=(y==2)&v
            same=(pred==y)&((y!=2)|(c.argmax(1)==payload))
            wordloss=-(np.log2(c[shape,payload])*(y==2))
            ml=-np.log2(q[shape,y])
            return dict(n=int(v.sum()),calendar_candidates=int((mask&v).sum()),
              event_recall=float((pred[update]==2).mean()),
              issued_new=int(((pred==2)&v).sum()),confirmed_hits=int(((pred==2)&update).sum()),
              cpi_mask_bits=float(ml[v].mean()),cpi_block_accuracy=float(same[v].mean()),
              exact_world=int((same&np.stack(other_success).all(0)&v).sum()),
              world_bits=float(np.stack(other_loss+[ml+wordloss])[:,v].mean()))
        res[k]=dict(all=score(all_),qualified_corpus_sensitivity=score(known_sensitivity))
    b0=old["world"]["conditional"]
    assert abs(res["original"]["all"]["world_bits"]-b0["equal_block_bits"])<1e-14
    assert res["original"]["all"]["exact_world"]==round(len(t)*b0["exact_token_top1"])
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      calendar_sha256=CPIPIN,original_metrics_sha256=sha256((f/"metrics.json").read_bytes()).hexdigest(),arms=res,
      unchanged_cpi_content=True,unchanged_other_blocks=True,direction_labels_read=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private.npz",t=t,y=y,**masks)
if __name__=="__main__":
    run(Path(sys.argv[1]))
