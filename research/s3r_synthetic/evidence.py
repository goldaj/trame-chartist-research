"""Audit and render a synthetic result. All input is local; no network calls."""
from __future__ import annotations

import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path

import numpy as np

from .codecs import WORLDS
from .run import SEEDS, ORIGINS, summarize

EXPECTED_ARMS = (
    "PRIOR", "LAG12_LOGIT", "RAW79", "RAW16", "F1", "P1", "E1", "REL1", "HIER1",
    "B1_RAW", "B1", "I1_BASE", "I1", "L1a_CATS", "L1a", "L1b_META", "L1b_WORD",
    "CX1_12", "CX1_32", "CX1_96", "CX1_192", "CX1_COPIES", "CX1_NOISE", "CX1_FUSED",
    "V1", "PST1", "PST_DIRECT",
)
FAMILIES = {
    "iid":"nul IID", "shape":"forme / rapide-lent", "event":"événement / âge",
    "wick":"mèches", "text":"texte arrivé", "innovation":"AR + innovation",
}


def read(path):
    raw=Path(path).read_bytes()
    if raw.startswith(b"\x1f\x8b"):
        raw=gzip.decompress(raw)
    return json.loads(raw)


def audit(d):
    assert d["status"]=="synthetic-only"
    rows=d["cohorts"]
    assert [(x["world"],x["seed"]) for x in rows]==[(w,s) for w in WORLDS for s in SEEDS]
    assert d["config"]["origins"]==ORIGINS.tolist()
    for x in rows:
        a=x["arms"]
        assert tuple(a)==EXPECTED_ARMS
        assert (x["n_aux"],x["n_train"],x["n_test"])==(840,980,700)
        assert np.all(np.diff(x["edges_bps"])>0) and len(x["centers_bps"])==8
        assert x["target_train_hash"]!=x["target_test_hash"]
        assert all(v==0 for v in a["RAW79"]["episode_delta_nll"])
        assert len(a["RAW79"]["episode_delta_nll"])==10
        assert a["CX1_192"]["dimensions"]==a["CX1_NOISE"]["dimensions"]==a["CX1_COPIES"]["dimensions"]==768
        assert a["CX1_FUSED"]["dimensions"]==192 and a["CX1_32"]["dimensions"]==128
        for z in a.values():
            assert 0<=z["brier_up"]<=1 and 0<=z["ba"]<=1
            assert np.isfinite(z["nll_bits"]) and z["nll_bits"]>=0 and z["crps_bps"]>=0
            assert len(z["model_hash"])==len(z["prediction_hash"])==64
            assert len(z["episode_delta_nll"])==10
    current=summarize(rows)
    for world, arms in current.items():
        for arm, vals in arms.items():
            for k,v in vals.items():
                target=d["summary"][world][arm][k]
                if isinstance(v,str):
                    assert target==v
                else:
                    np.testing.assert_allclose(target,v,rtol=0.,atol=1e-12)
    root=Path(__file__).parent
    for name,value in d["sources_sha256"].items():
        assert sha256((root/name).read_bytes()).hexdigest()==value,f"source différente: {name}"
    return len(rows),sum(len(x["arms"]) for x in rows)


def replay(a,b):
    for d in (a,b):
        audit(d)
    for x,y in zip(a["cohorts"],b["cohorts"],strict=True):
        assert x["target_train_hash"]==y["target_train_hash"]
        assert x["target_test_hash"]==y["target_test_hash"]
        for arm,u in x["arms"].items():
            v=y["arms"][arm]
            for k in ("model_hash","prefit_hash","prediction_hash","episode_delta_nll",
                      "nll_bits","brier_up","ba","crps_bps","mae_move_bps","mae_amplitude_bps"):
                assert u[k]==v[k],(x["world"],x["seed"],arm,k)


def render(d):
    n,m=audit(d)
    out=["# Matrice S3-R complète — qualification synthétique",
         "",f"**{n} cohortes monde × graine, {m} lignes bras × cohorte** (dont les priors,"
         " les professeurs directs et les témoins, pas autant de modèles entraînés).",
         "Les intervalles indicatifs sont en bits/origine, rééchantillonnés par épisode "
         "sur le Δ de log-loss apparié vs RAW79. Négatif = meilleur. Ils ne sont pas corrigés "
         "pour les comparaisons multiples et ne sont pas confirmatoires.","",
         "Les mesures par graine, empreintes et écarts par épisode sont dans "
         "[metrics.json.gz](metrics.json.gz). Temps d'ajustement et de prédiction indicatifs, "
         "hors préparation commune ; PST1 et codebooks ne doivent pas être comparés sur ce temps.", ""]
    for w in WORLDS:
        out.extend((f"## {FAMILIES[w]} ({w})","",
            "| Bras | Champs | Bits/origine | Δ vs RAW79 [IC 95 %] | Brier | BA % | CRPS bps | MAE mouv. bps | MAE amp. bps | s |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"))
        for k,r in d["summary"][w].items():
            lo,hi=r["ci95_Raw79"]
            out.append(f"| {k} | {r['dimensions']} | {r['nll_bits']:.4f} | {r['delta_Raw79']:+.4f} [{lo:+.4f} ; {hi:+.4f}] | "
                f"{r['brier_up']:.4f} | {r['ba']*100:.2f} | {r['crps_bps']:.3f} | "
                f"{r['mae_move_bps']:.3f} | {r['mae_amplitude_bps']:.3f} | {r['fit_and_predict_s']:.3f} |")
        out.append("")
    return "\n".join(out)+"\n"


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("metrics",type=Path)
    parser.add_argument("--replay",type=Path)
    parser.add_argument("--markdown",type=Path)
    flags=parser.parse_args()
    base=read(flags.metrics)
    n,m=audit(base)
    if flags.replay:
        replay(base,read(flags.replay))
        print(f"Replay vérifié : {m} scores, prédictions et états déterministes.")
    if flags.markdown:
        flags.markdown.write_text(render(base),encoding="utf-8")
    print(f"Validation des preuves : {n} cohortes et {m} lignes appariées.")


if __name__=="__main__":
    main()
