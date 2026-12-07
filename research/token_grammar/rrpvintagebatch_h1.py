"""Re-audit the H1-430 CSV vintage pairs with bounded supplemental captures."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from research.token_grammar.rrpvintagecsv_h1 import compare

def batch(folder,archives):
    report=compare(folder,archives)
    prior=json.loads((archives/"exotic430/metrics.json").read_text())
    persisted=[k for k,v in prior["results"].items() if v["status"]!="missing_download"]
    asked=[k for k in prior["results"] if k not in persisted]
    assert len(asked)==5 and len(persisted)==3
    assert all(report["results"][k]==prior["results"][k] for k in persisted)
    return dict(cycle="H1-433",fit=False,protocol="8682bda8f87cc643f7c126aa41685d5f4df4186b",
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        source_protocol=report["protocol"],checker_implementation_sha256=report["implementation_sha256"],
        repeated_only=asked,reused=persisted,results=report["results"])

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path);p.add_argument("archives",type=Path)
    a=p.parse_args()
    print(json.dumps(batch(a.folder,a.archives),indent=2,sort_keys=True))
