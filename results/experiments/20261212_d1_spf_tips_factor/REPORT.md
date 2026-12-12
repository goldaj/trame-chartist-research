# J+1 — Aucun des ajouts de taux n'améliore TWIN sur le second semestre 2021

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). TWIN reproduit sur les **1 826 clôtures UTC** historiques vérifiées : **54,521 %**. Pilote sur les **184 dates cibles de juillet–décembre 2021**, 183 couvertes, une en repli, 125 éditions de rendement dans cette partie. TRAIN 154 jours couverts et 107 éditions. Un jour est conservé sans taux lorsqu'il traverse la rupture méthodologique. IC appariés par mois (six blocs, descriptifs).

| Ajout à TWIN | BA | Brier | Δ BA vs TWIN (IC95 %), pts | Réparées / ajoutées |
|---|---:|---:|---:|---:|
| Aucun | 54,477 % | 0,250320 | — | — |
| Nominal 10 ans | 52,862 % | 0,250926 | −1,614 [−3,881 ; +0,058] | 8 / 11 |
| TIPS 10 ans | 52,336 % | 0,250524 | −2,141 [−4,415 ; −0,463] | 1 / 5 |
| Compensation de marché | 52,933 % | 0,249648 | −1,543 [−4,858 ; +2,196] | 13 / 16 |
| Nominal moins CPI d'enquête | 52,336 % | 0,250696 | −2,141 [−4,336 ; −0,426] | 8 / 12 |
| Horloge seule | 53,879 % | 0,251069 | −0,597 [−3,261 ; +2,368] | 4 / 5 |

Le nominal et le proxy SPF prédisent la même direction sauf **un jour**. Deux BA égales (SPF/TIPS) cachent des décisions différentes et ne démontrent pas un alias. La compensation améliore descriptivement le Brier mais ne bat ni TWIN, ni le témoin d'âge en BA. Ce test local ne conclut pas sur d'autres années, sur les horaires d'annonce ou sur des interactions avec l'or. La couverture du semestre ne suffit pas pour une confirmation. Source des taux : [qualification](../20261212_world_spf_nominal_tips_decomp/REPORT.md), deux XML épinglés et enquêtes de première édition.

Rejouer en enregistrant le [module TWIN](https://github.com/goldaj/trame-chartist-research/blob/main/results/experiments/20261212_valid_twin_reference_replay/check.py) en `twin_input.py`, puis `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python /chemin/vers/check.py DOSSIER_XML` depuis la racine des entrées gelées. Contrôles de parité, UTC, disponibilité et empreintes passés. Aucun accès réservé ni sortie individuelle.