# H1-208 FRICTIONGATE : le mouvement relatif au volume d'hier ne bat pas CUT

**55,659 %** contre **55,714 %** (−0,055 point ; intervalle apparié [−0,156 ; +0,047] point). Séparer les rapports : 55,598 %. Prendre le volume trois heures plus tôt : 55,663 %. Brier du candidat 0,245647 contre 0,245642 ; aucune preuve que le couplage prix–volume à heure UTC identique apporte un signal utile.

43 800 origines, dont 42 384 ajustables ; 456 décisions changent (1,04 % pondérés), 23 des 58 mois ajustables dépassent CUT. Les comparaisons portent sur des blocs entiers H1, sans information sur les ordres ou le carnet.

[Protocole avant score](../../../research/s3r_exotic/PROTOCOL_208_FRICTIONGATE.md) · [Code](../../../research/s3r_exotic/frictiongate_h1_208.py) · [Agrégats et empreintes](metrics.json). Deux exécutions identiques, fixtures causalité et trous OK. Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.frictiongate_h1_208 --out exotic208`. Réserves 2022–26 intactes.