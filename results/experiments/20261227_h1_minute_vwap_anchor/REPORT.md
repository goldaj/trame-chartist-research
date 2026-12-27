# H+1 · Ancre VWAP minute inter-venue

[Protocole avant calcul](PROTOCOL.md). 1451 TRAIN et 1451 DEV 2019, six bras. 4 archives M1 (174937 minutes présentes) et 4 fichiers H1 natifs vérifiés ; exclusion commune de 20 origines pour lacunes ou volume, dernière minute inutilisée, segments DEV 288/282/881. Fixtures PASS, deux exécutions identiques, aucune réserve.

| Bras | BA | Accuracy | Δ PRICE pp | Borne 5% pp | Réparations / dégradations vs PRICE |
|---|---:|---:|---:|---:|---:|
| LAST | 57.205 % | 57.202 % | 0.000 | 0.000 | 0 / 0 |
| PRICE | 57.205 % | 57.202 % | 0.000 | 0.000 | 0 / 0 |
| VWAP | 57.422 % | 57.547 % | 0.217 | -1.486 | 132 / 127 |
| RESID | 55.375 % | 55.479 % | -1.830 | -3.148 | 74 / 99 |
| BOTH | 57.098 % | 57.202 % | -0.107 | -1.471 | 109 / 109 |
| LAG | 57.205 % | 57.202 % | 0.000 | 0.000 | 0 / 0 |

**Conclusion** : VWAP 57,422 % contre PRICE/LAST 57,205 % (+0,217 pp ; borne −1,486), aucune amélioration confirmée. RESID 55,375 %, BOTH 57,098 %, LAG 57,205 %. Le contrôle de ratio quote/base confirme une ancre pondérée de Binance, mais elle n'est pas le prix Bitstamp, et le timestamp événementiel ne garantit pas la disponibilité historique réelle. Aucun CUT apparié, aucun retune, aucune promotion ; ne pas déduire une stratégie de placement.

Rejouer : `python run.py dossier_bitstamp_H1 dossier_binance_aout_septembre dossier_binance_novembre_decembre > metrics.json`. [Runner](run.py), [agrégats](metrics.json), SHA256 `759fd7999926042c7ee985605ec79d1e89c9df0dca3bfcd3e15a0a1f335ad687`. Aucun prix brut, poids ou résultat individuel publié.
