# H1-209 HARMONIC : l'intervalle entre accents du prix ne bat pas CUT

**55,612 %** contre **55,714 %** (−0,102 point ; intervalle apparié [−0,169 ; −0,038] point). Cadence sans pondérer par le signe du second accent : 55,687 % ; signes déplacés : 55,687 %. Brier du candidat 0,245632 contre 0,245642 ; le témoin déplacé obtient quasiment le même Brier. L'idée de tempo irrégulier n'apporte donc pas de gain de direction sous cette forme.

43 800 origines, dont 42 384 ajustables ; 189 décisions changent (0,43 % pondéré), 15 des 58 mois ajustables dépassent CUT. Les six accents sont relatifs à la fenêtre complète déjà observée, et ne seraient pas définis avant l'achèvement de cette fenêtre.

[Protocole avant score](../../../research/s3r_exotic/PROTOCOL_209_HARMONIC.md) · [Code](../../../research/s3r_exotic/harmonic_h1_209.py) · [Agrégats et empreintes](metrics.json). Deux exécutions identiques, fixtures causalité et trous OK. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.harmonic_h1_209 --out exotic209`. Réserves 2022–26 intactes.