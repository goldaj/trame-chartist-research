# H+1 · Écart inter-venue en contexte continu

[Protocole avant calcul](PROTOCOL.md). 1391 TRAIN, 1361 DEV 2019, six bras. 4 archives minute et 4 fichiers H1 natifs vérifiés ; 176 origines exclues (warmup, lacune ou volume), segments DEV 258/252/851. Dernière minute Binance inutilisée. Fixtures PASS, deux exécutions identiques, aucune réserve.

| Bras | BA | Brier | Δ LAST pp | Borne 5% pp | Δ LOCAL pp | Borne 5% pp |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 56.360 % | 0.24641 | 0.000 | 0.000 | 0.145 | -0.002 |
| LOCAL | 56.215 % | 0.24615 | -0.145 | -0.300 | 0.000 | 0.000 |
| BASIS | 56.508 % | 0.24481 | 0.148 | -0.287 | 0.293 | -0.146 |
| BASIS-RANK | 56.727 % | 0.24460 | 0.367 | -0.220 | 0.511 | -0.077 |
| LAG | 56.062 % | 0.24679 | -0.297 | -0.740 | -0.153 | -0.610 |
| BASIS-ONLY | 53.863 % | 0.24781 | -2.497 | -5.327 | -2.353 | -5.195 |

**Conclusion** : BASIS-RANK 56,727 % vs LAST 56,360 % (+0,367 pp, borne −0,220), vs LOCAL 56,215 % (+0,511 pp, borne −0,077). BASIS 56,508 %, LAG 56,062 %, BASIS-ONLY 53,863 %. Indices descriptifs faibles de complémentarité, aucun gain établi ; ne pas retuner les catégories ni choisir selon DEV. L'écart mélange cotations USD/USDT et prix d'échanges différents ; aucune preuve d'arbitrage ni de disponibilité réelle. Aucun CUT apparié, aucune promotion.

Rejouer : `python run.py dossier_bitstamp_H1 dossier_binance_aout_septembre dossier_binance_novembre_decembre > metrics.json`. [Runner](run.py), [agrégats](metrics.json), dont logloss et par mois, SHA256 `395bd387b03f17f538f7ad8a80bcffea77264e428d55c95227867ed66de0500d`. Aucun prix brut, poids ou résultat individuel publié.
