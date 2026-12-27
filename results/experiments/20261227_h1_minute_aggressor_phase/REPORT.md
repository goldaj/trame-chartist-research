# H+1 · Phase d'agression minute : résultats exploratoires

[Protocole avant ajustement](PROTOCOL.md), source gate corrigé avant fit après détection de lacunes. 1453 TRAIN août/septembre 2019, 1454 DEV novembre/décembre 2019 ; 174 937 bougies minute présentes (44 160 + 43 200 + 42 937 + 44 640), dont minute 59 de chaque heure jamais utilisée. 17 heures admissibles sur la grille native ont été exclues pour lacunes ou volume ; blocs DEV contigus de 289, 283, 882 origines. Prix et cible BTC/USD Bitstamp, information supplémentaire Binance BTCUSDT. Empreintes contrôlées ; fixtures PASS, deux exécutions identiques. Aucun accès à la réserve 2022–26.

| Bras | BA | Accuracy | Cellules ≥20 | Replis | Δ PRICE (pp) | Borne 5% (pp) | Réparations / dégradations |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.293 % | 57.290 % | 2 | 0 | 0.000 | 0.000 | 0 / 0 |
| PRICE | 57.293 % | 57.290 % | 4 | 0 | 0.000 | 0.000 | 0 / 0 |
| TOTAL | 56.033 % | 56.052 % | 8 | 0 | -1.261 | -1.955 | 15 / 33 |
| PHASE | 56.282 % | 56.396 % | 14 | 67 | -1.012 | -2.542 | 118 / 131 |
| CHANGE | 56.439 % | 56.534 % | 11 | 57 | -0.854 | -2.191 | 98 / 109 |
| LAG | 53.318 % | 53.232 % | 13 | 94 | -3.975 | -5.915 | 121 / 180 |

**Conclusion** : PRICE et LAST 57,293 %, aucune décision différente. TOTAL 56,033 %, PHASE 56,282 %, CHANGE 56,439 % : l'information d'agression ne surpasse pas le signe simple sur ce lot. PHASE surpasse son témoin LAG 53,318 % en valeur brute, insuffisant pour conclure à un apport utile. L'écart entre venues, les lacunes et le manque de preuve sur la disponibilité réelle à l'origine excluent toute conclusion opérationnelle live. Ne pas retuner les seuils sur ce lot. CUT 55,308 % sur dates distinctes : aucune comparaison appariée, aucune promotion.

Rejouer : `python run.py dossier_bitstamp_H1 dossier_binance_aout_septembre dossier_binance_novembre_decembre > metrics.json`. [Runner](run.py), [agrégats](metrics.json), SHA256 métriques `6a605dc700b9483c87f25b01f4cccfef6734ff50ddbe3e8d9d2ec30b4f430b1b`. Aucun prix brut, poids ou résultat individuel publié.
