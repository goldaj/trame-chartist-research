# H+1 · Transfert continu/symbolique BTC/LTC

[Protocole avant calcul](PROTOCOL.md), H1 BTC et D1 quatre cibles connus. 1351 TRAIN, 1312 DEV par actif 2019, 12 ajustements. Huit fichiers natifs vérifiés ; exclusion commune de 201 origines pour volume/médiane. Segments DEV contigus respectés. Actifs corrélés. Fixtures PASS, deux exécutions identiques, aucune réserve.

| Cible | Bras | BA | Brier | Δ LAST pp | Borne 5% pp | Réparations / dégradations vs LAST |
|---|---|---:|---:|---:|---:|---:|
| BTC | LAST | 56.882 % | 0.24554 | 0.000 | 0.000 | 0 / 0 |
| BTC | COUNTS | 55.673 % | 0.24852 | -1.209 | -2.486 | 60 / 75 |
| BTC | BINLOG | 56.058 % | 0.24584 | -0.824 | -1.903 | 41 / 50 |
| BTC | REAL | 56.364 % | 0.24782 | -0.518 | -2.141 | 106 / 112 |
| BTC | REALSIGN | 56.960 % | 0.24533 | 0.078 | 0.000 | 1 / 0 |
| BTC | QUAD | 56.918 % | 0.24373 | 0.036 | -1.660 | 78 / 78 |
| LTC | LAST | 53.611 % | 0.24890 | 0.000 | 0.000 | 0 / 0 |
| LTC | COUNTS | 53.508 % | 0.25212 | -0.104 | -2.039 | 190 / 185 |
| LTC | BINLOG | 54.270 % | 0.24873 | 0.659 | -0.737 | 73 / 63 |
| LTC | REAL | 54.388 % | 0.24750 | 0.777 | -1.014 | 142 / 123 |
| LTC | REALSIGN | 53.889 % | 0.24787 | 0.278 | -0.251 | 12 / 8 |
| LTC | QUAD | 53.443 % | 0.24836 | -0.169 | -1.778 | 131 / 129 |

**Conclusion** : LTC REAL 54,388 % contre LAST 53,611 %, borne négative ; REALSIGN 53,889 %, bénéfice quotidien non généralisé. BTC REALSIGN 56,960 % vs LAST 56,882 % (+0,078 pp, borne descriptive nulle), QUAD 56,918 % borne négative. Aucun gain confirmé ; aucun réglage après résultats. Le modèle continu ne résout pas la stagnation par lui-même. Pas de comparaison CUT appariée ni de promotion.

Rejouer : `python run.py dossier_bitstamp_BTC_H1 dossier_bitstamp_LTC_H1 > metrics.json`. [Runner](run.py), [agrégats](metrics.json), dont scores mensuels, SHA256 `7a20bbfefce99513144b96f659a9640126a431544db440474ff2b077514b8431`. Aucun prix brut, poids ou résultat individuel publié.
