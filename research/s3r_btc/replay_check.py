"""Re-fit one complete six-arm setting at each horizon and check model/prediction digests."""
import argparse
import json
from pathlib import Path
import torch

from . import run


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive",type=Path)
    opt=p.parse_args()
    torch.set_num_threads(1)
    root=json.loads(opt.archive.read_text())
    for h in run.HORIZONS:
        run.GLOBAL[h]=run.prepare(h)
        matches={r["arm"]:r for r in root["fits"] if
                 (r["horizon"],r["width"],r["depth"],r["mode"],r["seed"])==(h,16,1,"joint",20261026)}
        assert set(matches)==set(run.ARMS)
        for row,_,_ in run.worker(h,16,1,"joint",20261026,200):
            assert all(row[k]==matches[row["arm"]][k] for k in ("initial","final","prediction_sha256")), (h,row["arm"])
        print(h,"6 re-jeux exacts (état initial, état final, prédictions).",flush=True)
        del run.GLOBAL[h]


if __name__=="__main__":
    main()
