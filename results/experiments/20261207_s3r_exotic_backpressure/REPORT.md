# H1-212 BACKPRESSURE : la persistance du désaccord prix–flux ne bat pas CUT

**55,679 %** contre **55,714 %** (−0,035 point ; intervalle apparié [−0,060 ; −0,012] point). Témoin fréquence 55,674 %, flux réordonné 55,682 %. Le Brier est pratiquement inchangé, 0,245640 contre 0,245642 ; le témoin fréquence est légèrement meilleur (0,245631). La contiguïté n'apporte pas de gain attribuable.

43 800 origines, dont 37 434 éligibles et 36 414 ajustables ; 29 décisions changent (0,067 % pondérés), seulement six des 51 mois ajustables dépassent CUT. Les signes sont tirés d'agrégats de deux marchés. Rien n'identifie individuellement les ordres ou la causalité du mouvement.

[Protocole avant score](../../../research/s3r_exotic/PROTOCOL_212_BACKPRESSURE.md) · [Code](../../../research/s3r_exotic/backpressure_h1_212.py) · [Agrégats et empreintes](metrics.json). Deux exécutions identiques, causalité et trous OK. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.backpressure_h1_212 --private crossvenue02 --out exotic212`. Réserves 2022–26 intactes.