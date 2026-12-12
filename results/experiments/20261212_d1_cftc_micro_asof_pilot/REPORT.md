# J+1 : l’intérêt ouvert CME ne bat pas TWIN sur le pilote 2021

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Panel vérifié](../20261212_h1_cftc_micro_vintages_verified/REPORT.md). **98 jours sur 15 éditions TRAIN**, puis **109 jours appariés sur 17 éditions de suivi**. Les éditions ont poids égal à l'ajustement ; l'intervalle de suivi rééchantillonne des éditions, pas 109 jours supposés indépendants.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées |
|---|---:|---:|---:|
| TWIN | 57,766 % | 0,252728 | 0 / 0 |
| Intercept seul | 53,487 % | 0,251156 | 10 / 14 |
| Contrat standard seul | 52,594 % | 0,251610 | 9 / 14 |
| Total en équivalent BTC | 52,594 % | 0,251377 | 9 / 14 |
| Total brut en lots | 56,772 % | 0,251315 | 6 / 7 |
| Standard et part du micro | 51,752 % | 0,252212 | 7 / 13 |
| Standard et part du micro retardés d'une édition | 56,570 % | 0,254195 | 12 / 13 |

Les comparaisons par blocs contre TWIN restent compatibles avec zéro pour tous les candidats. L'équivalent BTC n'améliore pas le signe du standard ; la part du micro fait pire que ce dernier et que le témoin volontairement retardé. Le total en lots ne doit pas être interprété comme exposition, même lorsque son score est numériquement plus haut. Les résultats portent seulement sur ce petit lot, aucune variante retenue. Cibles Bitstamp recalculées sur clôtures UTC, perturbation des réponses du suivi sans effet sur fit ; réserve fermée, aucun ordre.

Rejeu : avec le [manifeste](../20261212_h1_cftc_micro_2021_panel/publication_dates.json) et le JSON local produit par [le collecteur filtré](../20261212_d1_cftc_micro_api_reconciliation/check.py), exécuter `PYTHONPATH=. python results/experiments/20261212_d1_cftc_micro_asof_pilot/check.py MANIFESTE JSON_LOCAL`. Aucun prix ou choix par origine publié.
