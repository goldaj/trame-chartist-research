"""D1-698: transport sealed daily TIC correction, no fit."""
import json
from hashlib import sha256
from pathlib import Path
from research.token_grammar import triscope as tr
from research.token_grammar import ticrelease_d1 as pilot
from research.token_grammar.tictransport_h1 import apply
PROTOCOL="658acd9f9b2fcc04be0b1ded899d310f4ea7be0a"
SEAL="40a6aca4fdadb59f433572f1bf597c17b184dd056039a2406154bcebc3d93b79"
PILOT_CODE="ec0ad4b0447ea2c1248754934e40351da931ea02dc455b0085838b339257814f"

def baseline():
    dt,ref=tr.daily_record(Path("."),38)
    return tuple(dt[k] for k in ("t","y","prior","additive")),ref

if __name__=="__main__":
    import sys
    out=Path(sys.argv[1])
    apply(pilot,Path(sys.argv[2]),SEAL,PILOT_CODE,tr.DAY,1826,baseline,out,PROTOCOL)
    p=out/"metrics.json";obj=json.loads(p.read_bytes())
    obj["wrapper_sha256"]=sha256(Path(__file__).read_bytes()).hexdigest()
    p.write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")
