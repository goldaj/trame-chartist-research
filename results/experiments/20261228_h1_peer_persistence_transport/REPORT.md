# Transfert H+1 de la persistance du compte des pairs

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/75511d2ae08ff477fbe700873353700e0813f0d7/results/experiments/20261228_h1_peer_persistence_transport/PROTOCOL.md). 21 évaluations, 256 chemins synthétiques, dont78 avec remplacement à compte égal. 12 archives natives Bitstamp BTC/LTC/ETH, 1455 TRAIN août–sept 2019, 1455 DEV nov–déc, support commun t≥8. Deux pairs seulement, au lieu de trois dans J+1, réinitialisation aux trous. Aucun retuning.

| Actif cible | LAST | COUNT | BREADTH-RUN | STEP | PREV | SWITCH | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | 57,119 | 55,833 | 55,967 | 56,047 | 55,094 | 55,522 | 54,887 |
| LTC | 53,637 | 53,637 | 52,089 | 52,149 | 53,210 | 53,835 | 51,190 |
| ETH | 55,407 | 54,789 | 54,468 | 54,604 | 55,415 | 54,789 | 54,132 |

BA en %. **ETH STEP54,604 contre COUNT54,789 et LAST55,407 %**, 23 R/25 H vs COUNT, −2 nettes, borne−0,895 pp. BREADTH54,468, 2 différences de décision vis-à-vis STEP. PREV55,415 contre LAST55,407, borne−1,087 pp. L'augmentation locale J+1 ne se retrouve pas sur H+1. BTC STEP56,047 vs COUNT55,833, +2 nettes, borne−1,009 pp et LAST57,119 supérieur ; BREADTH55,967. LTC STEP52,149 vs LAST/COUNT53,637. Dans les 1455 heures, ETH compte stable465, dont39 âge≥4; 71 changements de composition à compte égal. L'âge et la composition existent mais ne prouvent aucun gain prédictif.

Comparaison avec J+1 : ETH STEP reproduisait BREADTH-RUN en 2020–21 sur731 origines, mais perdait contre LAST en2019 et pas transport BTC. Autre horizon, autre période, deux pairs plutôt que trois : ce résultat est un essai de transport strictement exploratoire, pas une preuve d'effet horizon isolé.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python run.py <BTC2019> <LTC2019> <ETH2019>` ; SHA256 dans métriques, Python/NumPy un thread CPU. Pas de nouvelle archive, ni données brutes/poids exportés. CUT gelé non apparié, aucun 60 % confirmé, réserve fermée.
