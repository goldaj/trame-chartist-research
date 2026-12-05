"""Re-fit eight ratios arms at one saved setting per horizon."""
import argparse
import json
from pathlib import Path
import torch

from research.s3r_btc import run as historical
from .features import ARMS
from .run import load


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--previous",type=Path,required=True)
    p.add_argument("--current",type=Path,required=True)
    p.add_argument("--panels",type=Path,default=Path("."))
    args=p.parse_args()
    prior=json.loads((args.previous/"raw_aggregate.json").read_text())
    root=json.loads((args.current/"raw_aggregate.json").read_text())
    torch.set_num_threads(1)
    historical.ARMS=ARMS
    for h in historical.HORIZONS:
        historical.GLOBAL[h]=load(h,args.panels,prior)
        vals={r["arm"]:r for r in root["fits"] if
              (r["horizon"],r["width"],r["depth"],r["mode"],r["seed"])==(h,16,1,"joint",20261026)}
        assert set(vals)==set(ARMS)
        for r,_,_ in historical.worker(h,16,1,"joint",20261026,200):
            assert all(r[k]==vals[r["arm"]][k] for k in ("initial","final","prediction_sha256")), (h,r["arm"])
        print(h,"8 re-jeux exacts (état initial, état final, prédictions).",flush=True)
        del historical.GLOBAL[h]


if __name__=="__main__":
    main()
