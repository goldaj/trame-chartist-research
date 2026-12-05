"""Exploratory pairwise contrasts on the fixed synthetic panel."""
from __future__ import annotations

import argparse
import numpy as np

from .evidence import audit, read

PAIRS=(
    ("iid","CX1_32","PRIOR"),
    ("shape","CX1_96","CX1_32"),
    ("shape","CX1_192","CX1_32"),
    ("shape","CX1_COPIES","CX1_32"),
    ("shape","CX1_NOISE","CX1_32"),
    ("innovation","CX1_96","CX1_32"),
    ("innovation","CX1_192","CX1_96"),
    ("innovation","CX1_96","CX1_COPIES"),
    ("innovation","I1","I1_BASE"),
    ("event","E1","LAG12_LOGIT"),
    ("wick","B1","B1_RAW"),
    ("text","L1b_WORD","L1b_META"),
)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("metrics")
    args=parser.parse_args()
    d=read(args.metrics)
    audit(d)
    print("# Contrastes ciblés, ajoutés après calcul")
    print()
    print("Différence de log-loss appariée (bits/origine). Négatif favorise le premier bras.")
    print("Intervalles descriptifs à 95 %, 1 000 rééchantillonnages d'épisodes au sein des cohortes.")
    print("Sélection après lecture du run ; pas de correction multiple ni test confirmatoire.")
    print()
    print("| Monde | Bras | Témoin | Δ | IC 95 % |")
    print("|---|---|---|---:|---|")
    rng=np.random.default_rng(992)
    for w,a,b in PAIRS:
        rows=[x["arms"] for x in d["cohorts"] if x["world"]==w]
        diff=np.array([np.array(x[a]["episode_delta_nll"])-x[b]["episode_delta_nll"] for x in rows])
        draws=np.take_along_axis(diff[None,:,:],rng.integers(0,diff.shape[1],(1000,*diff.shape)),axis=2).mean(axis=(1,2))
        lo,hi=np.quantile(draws,(.025,.975))
        print(f"| {w} | {a} | {b} | {diff.mean():+.4f} | [{lo:+.4f} ; {hi:+.4f}] |")


if __name__=="__main__":
    main()
