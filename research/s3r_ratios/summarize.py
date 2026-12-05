"""Paired reporting versus the unchanged S3-R BTC reference run."""
import argparse
from collections import defaultdict
import gzip
from hashlib import sha256
import json
from pathlib import Path
import numpy as np

from research.s3r_btc.summarize import paired, key, agg, fmt
from research.s3r_btc.run import HORIZONS
from .features import ARMS,REF

MODES=("regression","joint")


def grouped(rows):
    groups=defaultdict(list)
    for r in rows:groups[r["horizon"],r["mode"],r["arm"]].append(r)
    for rows in groups.values():
        assert len(rows)==12 and len({(r["width"],r["depth"],r["seed"]) for r in rows})==12
    return groups


def cond_identity(rows):
    return [(r["width"],r["depth"],r["seed"],r["initial"],r["parameters"]) for r in rows]


def calc(old,new,old_pred,new_pred,panels):
    assert old["status"]=="historical_exploratory" and new["status"]=="historical_exploratory_ratios"
    assert (len(old["fits"]),len(new["fits"]),old["steps"],new["steps"])==(432,576,200,200)
    ref,alt=grouped(old["fits"]),grouped(new["fits"])
    out={}
    for h in HORIZONS:
        assert old["meta"][h]["cohort_sha256"]==new["meta"][h]["cohort_sha256"]
        f=np.load(panels/f"{h}.npz",allow_pickle=False)
        y,ts,anchor,actual=(f["monitor_"+k] for k in ("y","label_ts","anchor","target"))
        out[h]={}
        for mode in MODES:
            out[h][mode]={}
            for arm in ARMS:
                ref_rows,rows=ref[h,mode,REF[arm]],alt[h,mode,arm]
                assert cond_identity(ref_rows)==cond_identity(rows)
                p=np.array([new_pred[key(r)][0] for r in rows])
                q=np.array([old_pred[key(r)][0] for r in ref_rows])
                metrics=("ba","mae_bps","mae_usd","amp_mae","brier","brier_skill","accuracy","up_rate")
                a={k:agg(rows,k) for k in metrics}
                z={k:agg(ref_rows,k) for k in metrics}
                ci=paired(p,q,y,ts,anchor,actual)
                arm_row={"ref_arm":REF[arm],"old":z,"new":a,"ci":ci,
                    "delta_pp":100*(a["ba"]-z["ba"]),"delta_mae":a["mae_bps"]-z["mae_bps"],
                    "delta_amp":a["amp_mae"]-z["amp_mae"],
                    "mono_old":sum(n["up_rate"]>=.99 or n["up_rate"]<=.01 for n in ref_rows),
                    "mono_new":sum(n["up_rate"]>=.99 or n["up_rate"]<=.01 for n in rows),
                    "years":{yr:[agg([x[yr] for x in ref_rows],"ba"),agg([x[yr] for x in rows],"ba")] for yr in ("2020","2021")}}
                out[h][mode][arm]=arm_row
    return out,ref,alt


def md(res,ref,alt):
    lines=["# Matrice appariée BTC/USD : niveaux et ratios",
           "",
           "Chaque cellule fait la moyenne de 12 réglages identiques entre ancienne et nouvelle version. "
           "Δ BA en points face au témoin du même nom ; Δ prix et Δ amplitude en bps, négatif = mieux. "
           "IC mensuel descriptif, sans correction multiple. Brier uniquement en Joint.",
           "",
           "R-MOVE (mouvement relatif seulement) et R-LEVEL (niveaux seulement) sont tous deux comparés à G0b continu.",""]
    for h in HORIZONS:
        lines.extend((f"## {h}",""))
        for mode in MODES:
            lines.extend((f"### {'Huber seul' if mode=='regression' else 'Huber + direction (BCE)'}","",
                "| Langage | BA précédente → relative % | Δ BA [IC95 %] | MAE prix avant → après | Δ prix [IC95 %] | Δ amplitude | Brier avant → après | Mono avant → après |",
                "|---|---:|---|---:|---|---:|---:|---:|"))
            for arm,r in res[h][mode].items():
                lo,hi=r["ci"]["ba_pp_ci95"];l2,h2=r["ci"]["mae_bps_ci95"]
                a,b=r["old"],r["new"]
                lines.append(f"| {arm} | {fmt(a['ba'],True)} → {fmt(b['ba'],True)} | {r['delta_pp']:+.2f} [{lo:+.2f} ; {hi:+.2f}] | "
                    f"{fmt(a['mae_bps'])} → {fmt(b['mae_bps'])} | {r['delta_mae']:+.3f} [{l2:+.3f} ; {h2:+.3f}] | {r['delta_amp']:+.3f} | "
                    f"{fmt(a['brier'])} → {fmt(b['brier'])} | {r['mono_old']} → {r['mono_new']} |")
            lines.extend(("", "Delta BA par largeur/profondeur (moyenne des 3 graines) :","",
                "| Largeur / profondeur | G0a | G0b | G1 | G2 | CX32 | CX96 |",
                "|---|---:|---:|---:|---:|---:|---:|"))
            for w in (16,32):
                for d in (1,2):
                    vals=[]
                    for arm in ARMS[:6]:
                        x=[z for z in ref[h,mode,REF[arm]] if (z["width"],z["depth"])==(w,d)]
                        y=[z for z in alt[h,mode,arm] if (z["width"],z["depth"])==(w,d)]
                        vals.append(f"{100*(agg(y,'ba')-agg(x,'ba')):+.2f}")
                    lines.append(f"| {w} / {d} | "+" | ".join(vals)+" |")
            lines.append("")
    return "\n".join(lines)+"\n"


def main_cli():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--previous",type=Path,required=True)
    p.add_argument("--current",type=Path,required=True)
    p.add_argument("--panels",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    old,new=(json.loads((x/"raw_aggregate.json").read_text()) for x in (a.previous,a.current))
    with np.load(a.previous/"private_predictions.npz",allow_pickle=False) as pp, np.load(a.current/"private_predictions.npz",allow_pickle=False) as qq:
        res,ref,alt=calc(old,new,pp,qq,a.panels)
    a.out.mkdir(exist_ok=True,parents=True)
    data=dict(new,summary=res,reference_aggregate_sha256=sha256((a.previous/"raw_aggregate.json").read_bytes()).hexdigest())
    (a.out/"metrics.json.gz").write_bytes(gzip.compress((json.dumps(data,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n").encode(),compresslevel=9,mtime=0))
    (a.out/"MATRIX.md").write_text(md(res,ref,alt))
    for h in HORIZONS:
        for mode in MODES:
            print(h,mode," ".join(f"{ar}:{res[h][mode][ar]['new']['ba']*100:.2f}({res[h][mode][ar]['delta_pp']:+.2f})" for ar in ARMS))


if __name__=="__main__":
    main_cli()
