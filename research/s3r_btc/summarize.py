"""Generate aggregated evidence. Raw market panels and per-case predictions stay local."""
import argparse
from collections import defaultdict
import gzip
from hashlib import sha256
from pathlib import Path
import json
import numpy as np

from .run import ARMS,HORIZONS,SEEDS


def key(row):
    return "-".join(str(row[k]) for k in ("horizon","mode","width","depth","seed","arm"))


def agg(rows,k):
    items=[x[k] for x in rows if x[k] is not None]
    return None if not items else float(np.mean(items))


def paired(x,ref,y,panel_ts,anchor,actual):
    """Fixed settings average, monthly cluster bootstrap, never row/seed pseudo-replication."""
    mask0=y>0;mask1=y<0
    d=(np.sign(x)==np.sign(y)).astype(float)-(np.sign(ref)==np.sign(y)).astype(float)
    mae=(np.abs(anchor*np.exp(x/10000)-actual)-np.abs(anchor*np.exp(ref/10000)-actual))/anchor*10000
    months=panel_ts.astype("datetime64[s]").astype("datetime64[M]")
    sums=np.array([[d[:,mask0&(months==m)].mean(axis=0).sum(),mask0[months==m].sum(),
                    d[:,mask1&(months==m)].mean(axis=0).sum(),mask1[months==m].sum(),
                    mae[:,months==m].mean(axis=0).sum(),int((months==m).sum())]
                   for m in np.unique(months)])
    rng=np.random.default_rng(20261205)
    z=sums[rng.integers(0,len(sums),(2000,len(sums)))].sum(axis=1)
    dp=.5*(z[:,0]/z[:,1]+z[:,2]/z[:,3])*100
    dm=z[:,4]/z[:,5]
    return {"ba_pp_ci95":np.quantile(dp,(.025,.975)).tolist(),
            "mae_bps_ci95":np.quantile(dm,(.025,.975)).tolist(),"months":len(sums)}


def summarize(raw,origin,matrices):
    assert raw["status"]=="historical_exploratory" and raw["steps"]==200
    assert len(raw["fits"])==432
    groups=defaultdict(list)
    for r in raw["fits"]:groups[r["horizon"],r["mode"],r["arm"]].append(r)
    for i in groups.values():
        assert len(i)==12 and len({(j["width"],j["depth"],j["seed"]) for j in i})==12
    main={}
    for h in HORIZONS:
        q=np.load(origin/f"{h}.npz",allow_pickle=False)
        y,ts,anchor,actual=(q["monitor_"+k] for k in ("y","label_ts","anchor","target"))
        main[h]={}
        for mode in ("regression","joint"):
            main[h][mode]={}
            g0rows=groups[h,mode,"G0a"]
            ref=np.array([matrices[key(r)][0] for r in g0rows])
            for arm in ARMS:
                rows=groups[h,mode,arm]
                assert [(r["width"],r["depth"],r["seed"],r["initial"]) for r in rows]==[
                        (r["width"],r["depth"],r["seed"],r["initial"]) for r in g0rows]
                p=np.array([matrices[key(r)][0] for r in rows])
                entry={k:agg(rows,k) for k in ("ba","mae_bps","mae_usd","amp_mae","brier","brier_skill","accuracy","up_rate","seconds")}
                entry.update(delta_ba_pp=(entry["ba"]-agg(g0rows,"ba"))*100,
                             delta_mae_bps=entry["mae_bps"]-agg(g0rows,"mae_bps"),
                             delta_amp_bps=entry["amp_mae"]-agg(g0rows,"amp_mae"),
                             mono_count=sum(r["up_rate"]>=.99 or r["up_rate"]<=.01 for r in rows),
                             ci=paired(p,ref,y,ts,anchor,actual))
                main[h][mode][arm]=entry
    return main,groups


def fmt(x,acc=False):
    if x is None:return "n/a"
    return f"{100*x:.2f}" if acc else f"{x:.3f}"


def markdown(raw,main,groups):
    out=["# Matrice appariée BTC/USD Bitstamp",
         "",f"**{len(raw['fits'])} fits**, 12 réglages par grammaire × objectif × horizon, "
         "sur les mêmes origines et les mêmes graines. Période 2020–2021 exploratoire, pas un test vierge.",
         "BA en %, Δ BA en points face à G0a. Les intervalles en Δ BA et Δ prix rééchantillonnent les mois ; "
         "pas de correction de multiplicité ni de confirmation. MAE prix rapportée au cours à l’origine en bps. "
         "Brier skill : gain face à la fréquence TRAIN, pas à une prévision de difficulté variable. "
         "Un bras monoclasse annonce ≥ 99 % d'une seule direction.",""]
    for h in HORIZONS:
        z=raw["meta"][h]
        out.extend((f"## {h} — {z['n_train']} TRAIN / {z['n_monitor']} MONITOR","",
             f"MAE bps de persistance {fmt(raw['persistence'][h]['mae_bps'])}, de drift {fmt(raw['drift'][h]['mae_bps'])}, "
             f"de Ridge continu {fmt(raw['ridge'][h]['mae_bps'])}.",""))
        for mode,arms in main[h].items():
            out.extend((f"### {'Huber seul' if mode=='regression' else 'Huber + direction (BCE)'}","",
                "| Langage | BA % | Δ BA [IC 95 %] | MAE prix bps | Δ prix [IC 95 %] | MAE amp. bps | Brier | Mono/12 |",
                "|---|---:|---|---:|---|---:|---:|---:|"))
            for k,v in arms.items():
                lo,hi=v["ci"]["ba_pp_ci95"];l2,h2=v["ci"]["mae_bps_ci95"]
                out.append(f"| {k} | {fmt(v['ba'],True)} | {v['delta_ba_pp']:+.2f} [{lo:+.2f} ; {hi:+.2f}] | "
                           f"{fmt(v['mae_bps'])} | {v['delta_mae_bps']:+.3f} [{l2:+.3f} ; {h2:+.3f}] | "
                           f"{fmt(v['amp_mae'])} | {fmt(v['brier'])} | {v['mono_count']} |")
            out.extend(("", "Détail des configurations : BA moyenne sur trois graines.","",
              "| Largeur / profondeur | G0a | G0b | G1 | G2 | CX1-32 | CX1-96 |","|---|---:|---:|---:|---:|---:|---:|"))
            for w in (16,32):
                for d in (1,2):
                    vals=[fmt(agg([r for r in groups[h,mode,a] if r["width"]==w and r["depth"]==d],"ba"),True) for a in ARMS]
                    out.append(f"| {w} / {d} | "+" | ".join(vals)+" |")
            out.extend(("", "Par périodes ou régimes : BA moyenne sur grille. Les tertiles de volatilité "
                        "sont calculés sur l'écart type des retours passés TRAIN ; les tertiles d'amplitude "
                        "réalisée sont descriptifs uniquement (inconnus à l'origine).","",
                        "| Sous-groupe | N | G0a | CX1-32 | CX1-96 | Δ 96−G0a |",
                        "|---|---:|---:|---:|---:|---:|"))
            for name,j in [("2020",None),("2021",None)]+[(s,j) for s in ("volatility_regimes","realized_amplitude") for j in range(3)]:
                packs=[[(r[name] if j is None else r[name][j]) for r in groups[h,mode,a]] for a in ("G0a","CX1-32","CX1-96")]
                vals=[agg(p,"ba") for p in packs]
                label=name if j is None else f"{'Vol. passée' if name=='volatility_regimes' else 'Amplitude réalisée'} {j+1}"
                diff=None if vals[0] is None or vals[2] is None else (vals[2]-vals[0])*100
                out.append(f"| {label} | {packs[0][0]['n']} | "+" | ".join(fmt(v,True) for v in vals)+(f" | {diff:+.2f} |" if diff is not None else " | n/a |"))
            out.append("")
    return "\n".join(out)+"\n"


def main_cli():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--private-run",type=Path,required=True)
    p.add_argument("--panels",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    raw=json.loads((args.private_run/"raw_aggregate.json").read_text())
    with np.load(args.private_run/"private_predictions.npz",allow_pickle=False) as mats:
        result,groups=summarize(raw,args.panels,mats)
    args.out.mkdir(exist_ok=True,parents=True)
    ss=json.dumps(dict(raw,summary=result),ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n"
    blob=gzip.compress(ss.encode(),compresslevel=9,mtime=0)
    (args.out/"metrics.json.gz").write_bytes(blob)
    (args.out/"MATRIX.md").write_text(markdown(raw,result,groups))
    print("Fits",len(raw["fits"]),"metrics archive SHA256",sha256(blob).hexdigest())
    for h in HORIZONS:
        for mode in result[h]:
            print(h,mode,"BA (G0a, G0b, G1, G2, CX132, CX196)",
                  [round(100*result[h][mode][k]["ba"],2) for k in ARMS])


if __name__=="__main__":
    main_cli()
