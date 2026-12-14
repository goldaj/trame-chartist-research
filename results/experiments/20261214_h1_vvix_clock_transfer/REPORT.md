# H+1 · VIX et VVIX ne dépassent pas CUT sur trois années

Protocole préalable 8055965811c985d60229b49d42b8f62c84b956dc. 17 394 h TRAIN, 26 279 h MONITOR 2019–21 exactement appariées, no reserve. Données Cboe des closes, accès à minuit New York après séance comme convention, puis une séance de retard ; aucune garantie de millésime historique. Résidu ajusté en TRAIN (coefficient VIX 0,5713).

| Précision équilibrée | Horloge 1 | Horloge +1 séance |
|---|---:|---:|
| CUT d’origine | 55,964 % | 55,964 % |
| Marge CUT recalibrée | 55,628 % | 55,628 % |
| + âge de la séance | 55,597 % | 55,586 % |
| + VIX | 55,569 % | 55,576 % |
| + résidu VVIX | 55,566 % | 55,620 % |

L'écart VVIX − VIX est d'environ **−0,003** puis **+0,044** point ; les intervalles par mois contiennent zéro. Le bras complet reste inférieur à CUT chacune des trois années et sur les deux horloges. Avec l’horloge 1 : 1 128 corrections contre 1 181 nouvelles erreurs, Brier 0,245296 contre 0,245204. Une partie de l’écart s’explique par la simple recalibration : comparer seulement au bras recalibré aurait masqué la référence gelée. Aucun signal validé ni score sur 2022–26.
