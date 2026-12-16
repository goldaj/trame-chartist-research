# H+1 — L’ordre des chocs de prix et de volume ne dépasse pas CUT
Même BTC Bitstamp, seuil et apprentissage sur 8 760 heures 2017, deux lots de 17 519 heures. L'ordre des deux impulsions est visible en heures UTC ; une égalité ne donne pas l'ordre des transactions dans la bougie. Le témoin sans ordre garde l'âge le plus récent et le sens du choc de prix.

| Correction en ligne | 2018–19 | 2020–21 |
|---|---:|---:|
| CUT local | **57,27 %** | **55,31 %** |
| Avec ordre prix/volume | 56,83 % | 55,07 % |
| Sans le champ d’ordre | 56,95 % | 54,82 % |
| Horloge volume retardée d’une semaine | 56,89 % | 54,79 % |

L'écart à CUT est négatif sur les deux lots, et le gain face aux témoins change de signe. La perte de Brier est plus élevée que CUT et que le modèle sans ordre sur les deux lots. La version en ligne approche davantage CUT que la version figée, sans le dépasser. Le premier calcul technique avait utilisé des dates antérieures à 2017 pour les seuils ; écarté et remplacé par le protocole défini avant test, sans réglage à partir du score. Les prix et volumes sont observés sur la même place, pas deux sources indépendantes. Réserve fermée.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats et intervalles](results.json).
