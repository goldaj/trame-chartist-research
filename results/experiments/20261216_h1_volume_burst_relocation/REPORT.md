# H+1 — La concentration seule rivalise ponctuellement, pas la localisation

Volume agrégé sur six blocs de dix minutes d'une heure entièrement close, disponible avec une heure de prudence. Concentration = les deux blocs de tête représentent plus de la moitié du volume. Comparatif sur les mêmes 8 760 heures par année, avec amorce de 8 756 heures.

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| CUT | **56,830 %** | 53,807 % |
| Correcteur par côté et déplacement signé | 56,497 % | 53,846 % |
| Concentration seule en plus | 56,811 % | **54,201 %** |
| Concentration et lieu du pic | 56,463 % | 54,133 % |
| Concentration et lieu déplacé de deux blocs | 56,390 % | 53,918 % |

La concentration gagne +0,314 puis +0,355 point contre le correcteur sans volume, mais les intervalles par mois incluent zéro sur les deux lots. Face à CUT : −0,020 puis +0,394 point, intervalles incluant également zéro. Ajouter le lieu du pic fait baisser la direction par rapport à la concentration seule sur les deux lots et dégrade le Brier en 2020 ; le gain de BA contre le lieu déplacé contient zéro dans les deux lots. Ne pas traiter la localisation ainsi définie comme signal établi. Points et intervalles exploratoires, aucun seuil atteint.

Empreintes M1/BTC et contrôle de clôture et mutation hérités du parent ; fixture de concentration intacte malgré le déplacement. Rejeu un fil sous verrou H1 : `python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
