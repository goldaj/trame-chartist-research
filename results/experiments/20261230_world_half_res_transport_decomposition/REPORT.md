# WORLD — Décomposer le recul de HALF-RES-PEER

**Diagnostic, pas nouveau modèle.** [Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/a40cbd9e9ad8b24bbea28371c24cd839eabf9336) · [Code](run.py) · [Agrégats](results.json). Parité exacte des 24 BA du parent (4 actifs × 2 fenêtres × 3 bras), 24 sous-scores annuels supplémentaires, 48 scores/rejeux ; les 3 bras sont tous déjà ajustés. 16 SHA, 148 dates TRAIN, 188 préfixes causaux, 512 fixtures, deux sorties identiques (6,047 s / 4,789 s, un thread CPU, Python 3.12.16, NumPy 2.3.5), SHA-256 `8a3433e441a67ad29f8efc3eb491a761d77473678316382d88704415e2b93ddf`. Les bornes utilisent la nouvelle graine préenregistrée, elles ne sont donc pas des rejeux exacts de celles du parent.

| Actif | Période | LAST % | COUNT % | HALF-RES-PEER % | borne Δ LAST pp | borne Δ COUNT pp |
|---|---|---:|---:|---:|---:|---:|
| BTC | 2019–2019 | 51,005 | 51,651 | 56,437 | 1,298 | 0,946 |
| BTC | 2020–2021 | 57,362 | 57,365 | 53,373 | -7,546 | -7,183 |
| BTC | 2020–2020 | 59,651 | 57,679 | 53,994 | -10,221 | -7,637 |
| BTC | 2021–2021 | 55,642 | 57,022 | 52,937 | -7,075 | -8,669 |
| ETH | 2019–2019 | 56,510 | 52,652 | 52,915 | -7,155 | -3,392 |
| ETH | 2020–2021 | 55,271 | 57,356 | 53,530 | -4,054 | -6,476 |
| ETH | 2020–2020 | 55,730 | 56,924 | 52,537 | -6,678 | -8,720 |
| ETH | 2021–2021 | 54,810 | 57,786 | 54,529 | -3,314 | -6,572 |
| XRP | 2019–2019 | 58,100 | 56,267 | 56,463 | -3,735 | -3,452 |
| XRP | 2020–2021 | 56,684 | 55,998 | 55,242 | -3,316 | -3,234 |
| XRP | 2020–2020 | 58,814 | 58,047 | 57,045 | -3,924 | -4,375 |
| XRP | 2021–2021 | 54,600 | 54,010 | 53,484 | -4,170 | -4,127 |
| LTC | 2019–2019 | 53,709 | 54,557 | 55,330 | -2,647 | -3,655 |
| LTC | 2020–2021 | 53,245 | 51,372 | 53,489 | -2,864 | -0,678 |
| LTC | 2020–2020 | 55,844 | 55,016 | 56,892 | -3,847 | -2,500 |
| LTC | 2021–2021 | 50,649 | 47,707 | 50,098 | -5,270 | -1,742 |

La qualité des bascules (R−D)/(R+D) n'est pas la précision globale : elle se mesure uniquement sur les décisions qui diffèrent. Par classe, multiplier cette qualité par leur couverture donne le changement de rappel. La moitié de la somme des deux donne ΔBA. En BTC vs LAST, classe 0 : couverture 33,33 → 21,02 %, qualité +66,10 → +45,71 % ; classe 1 : couverture 29,26 → 27,64 %, qualité −38,18 → −63,64 %. Le signe du gain 2019 reposait déjà sur une compensation entre classes ; les corrections ne sont pas devenues plus nombreuses et leur qualité se dégrade. Les deux années récentes restent sous les témoins, pas seulement la combinaison 2020–21.

| Actif / référence | Recul du différentiel BA (pp) | Terme couverture (pp) | Terme qualité (pp) |
|---|---:|---:|---:|
| BTC / LAST | -9,421 | -3,030 | -6,391 |
| BTC / COUNT | -8,778 | -0,391 | -8,387 |
| ETH / LAST | 1,855 | 0,460 | 1,395 |
| ETH / COUNT | -4,089 | 0,145 | -4,233 |
| XRP / LAST | 0,195 | 0,195 | 0,000 |
| XRP / COUNT | -0,952 | 0,691 | -1,643 |
| LTC / LAST | -1,378 | 0,133 | -1,511 |
| LTC / COUNT | 1,344 | 2,006 | -0,662 |

Pour BTC vs LAST, **6,391 des 9,421 points de recul** correspondent au terme qualité des bascules (67,8 %), contre 3,030 points au terme couverture. Vs COUNT, qualité −8,387 sur −8,778 points (95,5 %). Il s'agit d'une décomposition descriptive exacte de l'écart de BA, pas d'une causalité identifiée. Aucun terme non alloué sur ces comparaisons. XRP montre un autre profil : changement de couverture seul vs LAST (qualité identique), mais aucune amélioration absolue. La faiblesse transférable n'est donc pas résolue par un simple enrichissement du nombre de déclenchements. Aucune règle modifiée ou promue et aucune mesure confirmatoire ; réserve 2022–26 fermée.

Reproduction : `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py ../20261230_world_relative_close_range/run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21 > results.json`. Les six dossiers locaux ne sont pas publiés. Aucun prix, prévision individuelle, poids ou résultat de placement.
