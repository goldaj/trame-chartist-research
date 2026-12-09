"""H1-932: transport both announced calendars to the hourly forecast origin."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.dualagenda_d1_844 import table, recalc, POLICY
from research.token_grammar.worldcalendar_d1_840 import CPIPIN,epoch
from research.token_grammar.triscope import DAY,H1
PROTOCOL="926a041f948526d2a4ce62dc84287c7234e1d394"

def gate(times,rows,midnight=False):
    target=times-3*H1;prior=target-H1
    hit=np.zeros(len(times),bool)
    for r in rows:
        t=epoch(r["assumed_payload_gate"])
        if midnight:t=(t//DAY+1)*DAY
        hit|=(prior>=epoch(r["asof"]))&(prior<t)&(target>=t)
    return hit

def check():
    f=[dict(asof="1970-01-01T22:00:00+00:00",assumed_payload_gate="1970-01-02T03:00:00+00:00")]
    assert gate(np.array([DAY+5*H1,DAY+6*H1,2*DAY+3*H1]),f).tolist()==[False,True,False]
    assert gate(np.array([DAY+5*H1,DAY+6*H1,2*DAY+3*H1]),f,True).tolist()==[False,False,True]

def run(out):
    check();f=Path("experiments-local/cpitimetable926/final_a.json")
    raw=f.read_bytes();assert sha256(raw).hexdigest()==CPIPIN
    doc=json.loads(raw)
    cpi=[v for v in doc["schedule"].values() if v["advance"]]+doc["manual_supplement"]
    assert len({v["assumed_payload_gate"] for v in cpi})==len(cpi)==10
    q=Path("experiments-local/worldhour928/first")
    src=(q/"metrics.json").read_bytes()
    p=np.load(q/"private.npz")
    tt=p["t"];i=np.arange(len(tt))
    ar={"none":{}}
    def update(name,mask):
        q=p[name+"_conditional_mask"].copy()
        q[mask]*=.2;q[mask,2]+=.8
        np.testing.assert_allclose(q.sum(1),1)
        return q
    a=update("CPI",gate(tt,cpi));b=update("M2",gate(tt,table()))
    c=update("M2",gate(tt,table(),True))
    ar.update(CPI={"CPI":a},M2_hour={"M2":b},M2_midnight={"M2":c},
              both_hour={"M2":b,"CPI":a},both_midnight={"M2":c,"CPI":a})
    res={}
    for k,data in ar.items():
        v=recalc(p,data,i)
        v["macro_update_hours"]=v.pop("macro_update_days")
        v["exact_macro_hours"]=v.pop("exact_macro_days")
        res[k]=v
    old=json.loads(src)["world"]["conditional"]
    assert abs(res["none"]["equal_block_bits"]-old["equal_block_bits"])<1e-14
    assert res["none"]["exact"]==round(len(tt)*old["exact_token_top1"])
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      calendar_sha256=CPIPIN,original_metrics_sha256=sha256(src).hexdigest(),fed_policy=POLICY,n=len(tt),arms=res,direction_read=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private.npz",t=tt,m2_hour=b,m2_midnight=c,cpi=a)
if __name__=="__main__":
    run(Path(sys.argv[1]))
