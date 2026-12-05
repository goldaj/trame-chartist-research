"""Re-fit the relative TRAME token matrix on the intact earlier BTC panels."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import json
import multiprocessing as mp
import time

import numpy as np
import torch

from research.s3r_btc import run as historical
from research.s3r_btc.panel import START_MONITOR,END_MONITOR
from .features import ARMS,Fit


def load(h, panels, prior):
    p=np.load(panels/f"{h}.npz",allow_pickle=False)
    tx,mx=(p[k+"_x"] for k in ("train","monitor"))
    ty,my=(p[k+"_y"] for k in ("train","monitor"))
    tt,mt=(p[k+"_label_ts"] for k in ("train","monitor"))
    assert tt.max()<START_MONITOR<=mt.min() and mt.max()<END_MONITOR
    cohort=historical.digest(tx,mx,ty,my,tt,mt)
    meta=dict(prior["meta"][h])
    if cohort!=meta["cohort_sha256"]:raise ValueError("unmatched BTC panel")
    fit=Fit.from_train(tx)
    a,cut_tr=fit.inputs(tx)
    b,cut_mon=fit.inputs(mx)
    pairs={key:(a[key],b[key]) for key in ARMS}
    origin_vol=np.digitize(mx.std(axis=1),np.quantile(tx.std(axis=1),(1/3,2/3)))
    realized=np.digitize(np.abs(my),np.quantile(np.abs(ty),(1/3,2/3)))
    meta["relative_fit"]={**fit.metadata(),"ratio_clipped_share_train":cut_tr,"ratio_clipped_share_monitor":cut_mon}
    return pairs,torch.from_numpy(ty/meta["scale_bps"]),my,p["monitor_anchor"],p["monitor_target"],mt,origin_vol,realized,meta


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--reference",type=Path,required=True,help="earlier run's raw_aggregate.json")
    p.add_argument("--panels",type=Path,default=Path("."))
    p.add_argument("--jobs",type=int,default=6)
    p.add_argument("--smoke",action="store_true")
    args=p.parse_args()
    prior=json.loads(args.reference.read_text())
    if prior["status"]!="historical_exploratory" or len(prior["fits"])!=432:
        raise ValueError("requires complete first BTC appaired run")
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    historical.ARMS=ARMS
    for h in historical.HORIZONS:historical.GLOBAL[h]=load(h,args.panels,prior)
    tasks=list(product(historical.HORIZONS,(16,) if args.smoke else (16,32),
                  (1,) if args.smoke else (1,2),("joint",) if args.smoke else ("regression","joint"),
                  historical.SEEDS[:1] if args.smoke else historical.SEEDS,(4 if args.smoke else 200,)))
    args.out.mkdir(exist_ok=True,parents=True)
    rows=[]
    preds={}
    t=time.perf_counter()
    with ProcessPoolExecutor(max_workers=args.jobs,mp_context=mp.get_context("fork")) as pool:
        for i,rs in enumerate(pool.map(historical.worker,*zip(*tasks)),1):
            for row,ret,prob in rs:
                sig="-".join(str(row[k]) for k in ("horizon","mode","width","depth","seed","arm"))
                preds[sig]=np.stack((ret,prob));rows.append(row)
            if args.smoke or i%6==0:print(f"{i}/{len(tasks)} groupes ({i*len(ARMS)} fits), {time.perf_counter()-t:.1f}s",flush=True)
    bare={k:prior[k] for k in ("persistence","ridge","drift")}
    bare.update(status="smoke" if args.smoke else "historical_exploratory_ratios",
        numpy=np.__version__,torch=str(torch.__version__),steps=tasks[0][-1],workers=args.jobs,
        wall=time.perf_counter()-t,meta={h:historical.GLOBAL[h][-1] for h in historical.HORIZONS},fits=rows)
    (args.out/"raw_aggregate.json").write_text(json.dumps(bare,ensure_ascii=False,allow_nan=False,indent=2)+"\n")
    np.savez_compressed(args.out/"private_predictions.npz",**preds)
    print("Fits ratios terminés :",len(rows),flush=True)


if __name__=="__main__":
    main()
