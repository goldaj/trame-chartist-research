"""D1-844: known M2 publication cycle with CPI schedule, unchanged payloads."""
import calendar,json,sys
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.worldtoken_d1_839 import NAMES
from research.token_grammar.worldcalendar_d1_840 import gates
PROTOCOL="bd13f7f1e7bae9529f9bcb6ef2634480bcd2f18f"
NY=ZoneInfo("America/New_York")
POLICY="https://www.federalreserve.gov/releases/h6/h6_technical_qa.htm"
NOTICE="https://www.federalreserve.gov/releases/H6/20201231/h6.pdf"
ASOF=datetime(2020,12,29,tzinfo=NY)

def table():
    days=[]
    for month in range(2,13):
        d=[x for x in range(1,calendar.monthrange(2021,month)[1]+1)
           if calendar.weekday(2021,month,x)==1][3]
        p=datetime(2021,month,d,13,tzinfo=NY)
        days.append(dict(asof=ASOF.isoformat(),scheduled_eastern=p.isoformat(),
                   assumed_payload_gate=(p+timedelta(hours=1)).isoformat()))
    assert [datetime.fromisoformat(x["scheduled_eastern"]).day for x in days]==[23,23,27,25,22,27,24,28,26,23,28]
    return days

def recalc(p,updated,idx):
    vals={};good=[];mll=[]
    for n in NAMES:
        st=p[n+"_mask"];w=p[n+"_payload"];r=p[n+"_conditional_word"]
        q=updated.get(n,p[n+"_conditional_mask"])
        decision=q.argmax(1);active=st==2
        ok=(decision==st)&(~active|(r.argmax(1)==w))
        prob=-np.log2(q[idx,st]);wl=-np.log2(r[idx,w])
        vals[n]=dict(n_updates=int(active.sum()),new_correct=int(((decision==2)&active).sum()),
            forecast_new=int((decision==2).sum()),state_bits=float(prob.mean()))
        good.append(ok);mll.append(prob+active*wl)
    active=(p["M2_mask"]==2)|(p["CPI_mask"]==2)
    s=np.stack(good).all(0)
    return dict(blocks=vals,exact=int(s.sum()),exact_macro_days=int((s&active).sum()),
                macro_update_days=int(active.sum()),equal_block_bits=float(np.stack(mll).mean()))

def run(out):
    m0=Path("experiments-local/worldtoken839/first")
    m1=Path("experiments-local/worldcalendar840/first")
    p=np.load(m0/"private.npz");v=np.load(m1/"private.npz")
    old=json.loads((m0/"metrics.json").read_text())
    cpi=json.loads((m1/"metrics.json").read_text())
    t=p["t"];np.testing.assert_array_equal(t,v["t"])
    idx=np.arange(len(t));t0=table()
    arms={"none":{}, "CPI":dict(CPI=v["scheduled"])};pred={}
    for j,k in ((0,"M2"),(-1,"early"),(1,"late")):
        flag=gates(t,t0,j)
        q=p["M2_conditional_mask"].copy()
        q[flag]*=.2;q[flag,2]+=.8
        np.testing.assert_allclose(q.sum(1),1)
        arms[k]=dict(M2=q)
        if j==0:arms["both"]=dict(M2=q,CPI=v["scheduled"])
        pred[k]=q
    results={k:recalc(p,v,idx) for k,v in arms.items()}
    for k,value in (("none",old["world"]["conditional"]["equal_block_bits"]),
                    ("CPI",cpi["arms"]["scheduled"]["all"]["world_bits"])):
        assert abs(results[k]["equal_block_bits"]-value)<1e-14
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      evidence=[POLICY,NOTICE],n=len(t),fed_calendar=t0,direction_read=False,fit=False,arms=results,
      old_metrics_sha256=sha256((m0/"metrics.json").read_bytes()).hexdigest(),
      earlier_calendar_sha256=sha256((m1/"metrics.json").read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private.npz",t=t,m2=p["M2_mask"],cpi=p["CPI_mask"],**pred)
if __name__=="__main__":
    run(Path(sys.argv[1]))
