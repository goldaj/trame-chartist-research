"""H1-635: release calendar only, no reading or fitting market data."""
from datetime import datetime,timedelta
from hashlib import sha256
from pathlib import Path
import json
from research.token_grammar import ppiwaitmask_d1 as cal
from research.token_grammar import borderrebound_d1 as c20,bordercalendar_d1 as c21
PROTOCOL="d5216e41fc4e721e4ec215da8617146304b271a8"
H=timedelta(hours=1);D=24*H
def gate(t,k):
    t=t+H
    return (t+H).replace(minute=0) if k==H else (t+D).replace(hour=0,minute=0)
def tally(src,k,depth):
    span=72 if k==H else 6
    roots=[max(v[:depth]) for v in src]
    assert all((b-a)>=span*k for a,b in zip(roots,roots[1:]))
    complete=[a+span*k for a in roots]
    stats={y:{"calendar_origins":0,"calendar_editions":0,"post_gate_origins":0,"post_gate_editions":0} for y in (2020,2021)}
    for j,a in enumerate(roots):
        if j==0:continue
        row=stats[a.year];row["calendar_editions"]+=1;row["calendar_origins"]+=span
        ok=0
        for i in range(1,span+1):
            t=a+i*k
            cut=t.replace(day=1,hour=0,minute=0,second=0)-20*k
            n=sum(e<cut for e in complete[1:])
            ok+=n>=15 and n*span>=(720 if k==H else 90)
        row["post_gate_origins"]+=ok;row["post_gate_editions"]+=bool(ok)
    return stats
def main():
    c=cal.cal.c.clock
    mx=c20.MXP+c21.early.MXP+c21.middle.MXP+c21.LAST
    ix={}
    for sd,m,*_ in mx:
        assert m not in ix
        ix[m]=c.utc(c.date(sd[4:]+sd[:4]),8,30)
    raw=[]
    for z in cal.dates():
        if z["month"] not in ix:continue
        raw.append((z["month"],ix[z["month"]],datetime.fromisoformat(z["ppi_utc"]),datetime.fromisoformat(z["g17_utc"])))
    assert len(raw)==24
    shapes={};collisions=[]
    for name,k in (("h1",H),("d1",D)):
        s=[tuple(gate(t,k) for t in entry[1:]) for entry in raw]
        shapes[name]={v:tally(s,k,i) for i,v in enumerate(("mxp","mxp_ppi","all_three"),1)}
    for m,a,b,g in raw:
        assert a!=g
        if gate(a,D)==gate(g,D):
            collisions.append(dict(reference=m,mxp=a.isoformat(),g17=g.isoformat(),h1_industry_after_mxp=(gate(g,H)-gate(a,H))//H))
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      coverage=shapes,mxp_g17_day_collisions=collisions,market_data_read=False,no_fit=True,reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()
