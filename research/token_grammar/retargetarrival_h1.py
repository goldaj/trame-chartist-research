"""Audit retarget clock availability with the exact H1-543 header responses."""
import csv
from datetime import datetime,timezone
from hashlib import sha256
import json
from pathlib import Path
import sys
PROTOCOL="06b8c377595b9274cbd2cea3ede8d7ec369618ad"
TAPE="92b0f7347fd67a95fe5bb7473534b1d7194ad509c21b6f51013cbf62ab7d5560"
HEADER_REPORT="40ce429dbaf04e0ef6a63930a030c20213a115cf6e2c3686385ae49009b03e19"
HEIGHTS=(628992,631008)
HOUR=3600000
def gate(times):
    return ((max(times)+2*HOUR-1)//HOUR)*HOUR
def iso(t):
    return datetime.fromtimestamp(t/1000,timezone.utc).isoformat(timespec="milliseconds")
def run(root,out):
    assert gate([HOUR,0])==2*HOUR and gate([HOUR+1,0])==3*HOUR
    tape=Path("exotic393/private/tape.csv");p=Path("exotic543/a/metrics.json")
    assert sha256(tape.read_bytes()).hexdigest()==TAPE
    raw=p.read_bytes()
    assert sha256(raw).hexdigest()==HEADER_REPORT
    pin={r["boundary"]:r["sha256"] for r in json.loads(raw)["boundaries"]}
    with tape.open() as f:
        focus={str(h+i) for h in HEIGHTS for i in range(7)}
        rows={}
        for h,x,t in csv.reader(f):
            if h in focus:
                assert int(h) not in rows
                rows[int(h)]=(x,int(t))
    records=[]
    for h in HEIGHTS:
        b=(root/f"{h}.json").read_bytes()
        assert sha256(b).hexdigest()==pin[h]
        k=json.loads(b)
        assert [x["height"] for x in k]==list(range(h+6,h-4,-1))
        assert all(x["previousblockhash"]==y["id"] for x,y in zip(k,k[1:]))
        m=list(reversed(k[:7]))
        assert all(rows[x["height"]][0]==x["id"] for x in m)
        network=[rows[x["height"]][1] for x in m];header=[1000*x["timestamp"] for x in m]
        d=[a-b for a,b in zip(network,header)]
        records.append(dict(h=h,matched_hashes=len(m),received=iso(network[0]),sixth_received=iso(network[-1]),
                            difference_ms=d,observation_gate=iso(gate(network)),header_gate=iso(gate(header))))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,tape_sha256=TAPE,header_report_sha256=HEADER_REPORT,
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),boundaries=records),indent=2,sort_keys=True)+"\n")
if __name__=="__main__":run(Path(sys.argv[1]),Path(sys.argv[2]))
