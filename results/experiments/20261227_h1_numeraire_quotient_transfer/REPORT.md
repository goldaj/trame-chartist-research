# H+1 · Quotient inter-devise USD/EUR

[Protocole avant calcul](PROTOCOL.md). 2109 TRAIN T1 2018, 2184 DEV T2 2018, deux cibles, 12 ajustements. 12 fichiers natifs vérifiés ; support commun. Fixtures PASS, deux exécutions identiques, aucune réserve.

| Cible | Bras | BA | Accuracy | Δ LAST pp | Borne 5% pp | Δ OTHER pp | Borne 5% pp |
|---|---|---:|---:|---:|---:|---:|---:|
| USD | LAST | 57.205 % | 57.189 % | 0.000 | 0.000 | 0.000 | 0.000 |
| USD | OTHER | 57.205 % | 57.189 % | 0.000 | 0.000 | 0.000 | 0.000 |
| USD | CHANGE | 57.205 % | 57.189 % | 0.000 | 0.000 | 0.000 | 0.000 |
| USD | LEVEL | 57.401 % | 57.418 % | 0.197 | -1.991 | 0.197 | -1.991 |
| USD | BOTH | 55.473 % | 55.632 % | -1.732 | -3.210 | -1.732 | -3.210 |
| USD | LAG | 57.393 % | 57.372 % | 0.188 | -1.025 | 0.188 | -1.025 |
| EUR | LAST | 55.028 % | 54.991 % | 0.000 | 0.000 | 0.000 | 0.000 |
| EUR | OTHER | 55.028 % | 54.991 % | 0.000 | 0.000 | 0.000 | 0.000 |
| EUR | CHANGE | 55.028 % | 54.991 % | 0.000 | 0.000 | 0.000 | 0.000 |
| EUR | LEVEL | 55.028 % | 54.991 % | 0.000 | 0.000 | 0.000 | 0.000 |
| EUR | BOTH | 54.440 % | 54.304 % | -0.589 | -1.190 | -0.589 | -1.190 |
| EUR | LAG | 55.460 % | 55.311 % | 0.431 | -0.872 | 0.431 | -0.872 |

**Conclusion** : USD LEVEL 57,401 % vs LAST 57,205 %, borne négative ; EUR LAG 55,460 % vs LAST 55,028 %, borne négative. Aucun gain du quotient confirmé. Concordance cible USD/EUR 84,936 % (15,064 % de désaccords) malgré même exchange et BTC. Le LAST USD évalué sur l'étiquette EUR fait 54,009 %, le LAST EUR sur l'étiquette USD 54,559 %. Le choix de numéraire change le problème de prévision, pas uniquement l'alphabet. Quotient implicite ≠ taux FX indépendant. Origines événementielles, aucune preuve de disponibilité réelle ; aucun CUT apparié, aucun retune ni promotion.

Rejouer : `python run.py dossier_bitstamp_BTCUSD_H1 dossier_bitstamp_BTCEUR_H1 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), SHA256 `abf677d3b0a97f818b9372efbcca23dc7de35df717a1b1994eb7a78cd23554fc`. Aucun prix brut, poids ou résultat individuel publié.
