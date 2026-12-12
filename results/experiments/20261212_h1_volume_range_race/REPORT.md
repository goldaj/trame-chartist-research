# Le volume et l’amplitude ne gagnent pas la course à H+1

[Protocole avant score](PROTOCOL.md) · [Code](check.py). BTC Bitstamp M1 : 8 589 exemples d'entraînement 2020 et 8 759 origines 2021. Horloge et seuil de l'heure précédente seulement. La course atteint les deux seuils 7 176 fois, dont 352 à la même minute (ordre inconnu).

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées |
|---|---:|---:|---:|
| CUT | **53,813 %** | **0,248218** | – |
| Calibration seule | 53,813 % | 0,248861 | 0 / 0 |
| Dépassements sans ordre | 53,808 % | 0,248838 | 18 / 19 |
| Ordre volume/amplitude | 53,808 % | 0,248805 | 18 / 19 |

La course modifie la probabilité par rapport au témoin sans ordre aux 7 176 origines où les deux seuils sont franchis, mais **zéro direction**. Elle n'améliore pas le Brier de CUT et n'apporte aucun gain directionnel. Résultat distinct d'un alias des tokens : les représentations changent, le décodeur gelé ne change pas ses décisions. Inverser les réponses de suivi ne change aucune estimation. Pas de nouveau réglage, réserve, ordres ni données par cas.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_h1_volume_range_race/check.py`.