# Résidu du rendement contre moyenne et médiane des pairs — J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/11d816e0ab61254fbbe42c6ffc4f1237921fa98b/results/experiments/20261228_world_d1_peer_mean_median_residual/PROTOCOL.md). 88 évaluations, 625 configurations synthétiques ×4 cibles, 16 SHA Bitstamp natifs BTC/ETH/XRP/LTC USD, 330/695 TRAIN et 365/731 DEV 2019/2020–21. Moyennes exactes, médianes et amplitudes des rendements close-to-close déjà observés. Pas de modification de la cible ni choix de seuil.

| Bras | BTC 19 | ETH 19 | XRP 19 | LTC 19 | BTC 20–21 | ETH 20–21 | XRP 20–21 | LTC 20–21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 51,005 | 56,510 | 58,100 | 53,709 | 57,362 | 55,271 | 56,684 | 53,245 |
| COUNT | 51,968 | 53,396 | 56,689 | 54,332 | 59,011 | 55,506 | 57,029 | 51,533 |
| RANK | 50,090 | 51,965 | 53,054 | 50,938 | 56,139 | 50,973 | 55,099 | 52,508 |
| RES | 51,436 | 47,691 | 54,955 | 55,218 | 58,015 | 56,031 | 56,412 | 50,593 |
| MEDRES | 50,225 | 54,198 | 56,124 | 55,000 | 56,703 | 55,354 | 56,285 | 52,870 |
| SKEW | 51,137 | 54,287 | 53,627 | 53,356 | 57,849 | 54,152 | 55,854 | 51,237 |
| MEAN | 51,968 | 53,641 | 56,086 | 55,188 | 59,011 | 55,755 | 57,235 | 54,105 |
| MAG | 51,737 | 50,681 | 53,258 | 52,838 | 57,028 | 49,909 | 57,319 | 51,469 |
| DISP | 50,155 | 54,120 | 57,564 | 57,973 | 56,546 | 56,473 | 56,236 | 52,054 |
| JOINT | 50,508 | 51,640 | 53,507 | 52,950 | 54,856 | 51,362 | 55,068 | 51,413 |
| LAGRES | 50,871 | 59,596 | 56,282 | 52,305 | 50,250 | 56,363 | 53,856 | 50,673 |

BA en %.

- BTC RES 58,015 % contre COUNT 59,011 %, −5 correctes nettes, borne −2,603 point. RES et MEDRES diffèrent sur 65/731 dates de 2020/21 ; le signe de la moyenne des pairs reproduit exactement les décisions COUNT dans les deux fenêtres. JOINT et MAG sous la référence. Aucun gain transporté sur BTC.
- ETH LAGRES 59,596 % en 2019 contre COUNT 53,396 %, +21 correctes nettes, borne +3,257 contre COUNT et +2,560 contre MEDRES. 2020/21 56,363 % contre 55,506 %, +4 nettes, borne −1,547 ; l'effet reste ponctuellement positif mais pas confirmé. Le candidat courant RES fait 47,691 % en 2019 puis 56,031 %, et ne donne pas une attribution temporelle.
- LTC DISP 57,973 % en 2019 +13 nettes vs COUNT, borne +1,963 mais −0,469 contre MEDRES ; 2020/21 52,054 % contre COUNT51,533, +2 nettes borne −0,631. MEAN LTC 54,105 % en 2020/21 vsCOUNT51,533, +17 nettes borne +0,424, mais inférieur au contrôle RANK/MEDRES selon intervalle et ne se distingue pas de façon robuste de LAST. Pas de gain confirmé.

**Quotient médian.** Sur toute origine, r_cible>médiane des 3 pairs si et seulement si au moins deux rendements pairs sont strictement inférieurs. Avec zéro égalité à la médiane mesurée sur 1 426 origines communes par cible, MEDRES est exactement le regroupement des quatre rangs (0,1) vs (2,3). Les probabilités et décisions de tables lissées peuvent néanmoins différer parce que regroupement et prior changent. La moyenne ajoute un degré de liberté authentique, mais pas un effet directionnel transporté.

TWIN 56,317% gelé descriptif. Reproduction `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python evaluate.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`. Agrégats uniquement. Aucun 60% confirmé, réserve fermée.
