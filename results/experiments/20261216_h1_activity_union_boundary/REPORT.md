# H1 — L’union des impulsions de prix et de volume change les coupes, pas le verdict

| Bras | 2020, 8 760 heures | 2021, 8 760 heures |
|---|---:|---:|
| CUT local | **56,830 %** | 53,807 % |
| Union : coïncidence comptée une fois | 56,115 % | 53,563 % |
| Somme : coïncidence comptée deux fois | 56,594 % | 53,256 % |
| Union, volume déplacé de quatre heures | 56,527 % | **54,057 %** |

L’union se distingue de la somme par le token de clôture sur 6 538 et 6 501 origines; elle est cependant en dessous de CUT sur les deux lots, avec 413 corrections/475 nouvelles erreurs puis 670/693. Face à CUT : −0,716 pt en 2020 (intervalle par mois [−1,431 ; −0,019]), −0,244 pt en 2021 ([−0,939 ; +0,430]). Le léger dépassement de CUT en 2021 est celui du **témoin** désynchronisé et n'est pas répliqué. Le Brier de l’union est aussi moins bon : 0,244749 / 0,248738 contre 0,244244 / 0,248220.

Médianes calculées sur les 12 heures antérieures à chaque pas, bloc de douze pas entièrement observable, réinitialisé à gauche. Les deux tests synthétiques (coïncidence et mutation future) passent. Définition du token : âge de la dernière sortie et taille du résidu. La réserve n’est pas ouverte. Rejouer avec `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py`, mêmes parents [épinglés](../20261216_h1_eth_prewarm_90day/REPORT.md). [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
