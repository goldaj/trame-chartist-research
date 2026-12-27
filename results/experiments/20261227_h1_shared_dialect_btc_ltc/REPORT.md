# H+1 · Dialecte partagé BTC/LTC : résultats

[Protocole avant calcul](PROTOCOL.md), résultat J+1 connu. 1349 origines TRAIN août/septembre 2019, 1309 DEV novembre/décembre ; exclusion commune de 206 origines à volume nul dans la fenêtre. Huit fichiers natifs vérifiés ; SHA LTC correspondent aux pilotes du 19 décembre. Deux actifs corrélés, deux objectifs distincts, 16 ajustements et non 16 expériences indépendantes. Fixtures PASS, deux exécutions identiques, aucune réserve 2022–26.

| Actif | Grammaire | Mode | BA | Accuracy | Δ NATIVE même état pp | Borne 5% pp | Δ NATIVE LAST pp | Borne 5% pp |
|---|---|---|---:|---:|---:|---:|---:|---:|
| BTC | LAST | NATIVE | 56.862 % | 56.837 % | 0.000 | 0.000 | 0.000 | 0.000 |
| BTC | LAST | EX | 56.862 % | 56.837 % | 0.000 | 0.000 | 0.000 | 0.000 |
| BTC | LAST | POOL | 56.862 % | 56.837 % | 0.000 | 0.000 | 0.000 | 0.000 |
| BTC | LAST | MIX | 56.862 % | 56.837 % | 0.000 | 0.000 | 0.000 | 0.000 |
| BTC | DIALECT | NATIVE | 55.721 % | 55.768 % | 0.000 | 0.000 | -1.141 | -2.480 |
| BTC | DIALECT | EX | 54.216 % | 54.393 % | -1.504 | -3.834 | -2.646 | -4.801 |
| BTC | DIALECT | POOL | 53.798 % | 54.011 % | -1.922 | -4.081 | -3.063 | -5.337 |
| BTC | DIALECT | MIX | 53.798 % | 54.011 % | -1.922 | -4.081 | -3.063 | -5.337 |
| LTC | LAST | NATIVE | 53.505 % | 53.400 % | 0.000 | 0.000 | 0.000 | 0.000 |
| LTC | LAST | EX | 53.505 % | 53.400 % | 0.000 | 0.000 | 0.000 | 0.000 |
| LTC | LAST | POOL | 53.505 % | 53.400 % | 0.000 | 0.000 | 0.000 | 0.000 |
| LTC | LAST | MIX | 53.505 % | 53.400 % | 0.000 | 0.000 | 0.000 | 0.000 |
| LTC | DIALECT | NATIVE | 53.392 % | 53.782 % | 0.000 | 0.000 | -0.113 | -2.080 |
| LTC | DIALECT | EX | 53.136 % | 53.170 % | -0.256 | -2.491 | -0.369 | -1.671 |
| LTC | DIALECT | POOL | 53.180 % | 53.552 % | -0.212 | -1.505 | -0.325 | -2.468 |
| LTC | DIALECT | MIX | 53.180 % | 53.552 % | -0.212 | -1.505 | -0.325 | -2.468 |

**Conclusion** : BTC LAST 56,862 % pour les quatre modes ; LTC LAST 53,505 % pour les quatre modes, décisions strictement identiques aux NATIVE-LAST (0 changement). DIALECT natif BTC 55,721 %, EX 54,216 %, POOL/MIX 53,798 % ; LTC DIALECT natif 53,392 %, EX 53,136 %, POOL/MIX 53,180 %. Aucun gain de transfert sur ce lot horaire ; à effectif égal pour EX, même résultat négatif que MATCH J+1. Ne pas généraliser à d'autres actifs ou retuner sur DEV. Bootstrap circulaire sur origines admissibles (lacunes possibles liées aux exclusions) ; pas de garantie de latence de réception. Aucun CUT apparié, aucune promotion.

Rejouer : `python run.py dossier_bitstamp_BTC_H1 dossier_bitstamp_LTC_H1 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), SHA256 `469e49859013a1160f16da650ed948d36db5a4555becef538c539c753aeb29a0`. Aucun prix brut, poids ou résultat individuel publié.
