# VALID — où le PGCD change-t-il vraiment une décision ?

H1-1027 : mêmes 43 800 origines, même masque de clôtures pour les deux règles, pas de réentraînement dans cet audit. Les scores « gains / pertes » désignent les cas où le PGCD a raison et son témoin tort, puis le contraire.

| Front à l'origine | Origines | TRAIN long | TRAIN court |
|---|---:|---:|---:|
| PGCD réellement retardé | 2 971 | 4 / 1 | 2 / 0 |
| PGCD et quatrième événement coïncident | 36 333 | 6 / 6 | 7 / 4 |
| Pas de clôture PGCD | 4 496 | 0 / 2 | 1 / 1 |

La règle décale 7,56 % des 39 304 clôtures. Elle change la décision sur seulement **5** des origines réellement déplacées en long et **2** en court. La correction est ajustée sur les fenêtres complètes, avec des proportions de bougies même sans clôture : les coefficients réajustés expliquent que les décisions puissent changer sans frontière déplacée. L'avantage global ne peut donc pas être attribué en bloc à la nouvelle frontière. Aucun seuil choisi sur ces strates, pas de nouveau candidat retenu.

UTC à t−3 h, mêmes observations et cibles, deux exécutions identiques, aucune prédiction par cas publiée ni accès à la réserve. Reproduction : `PYTHONPATH=. python research/trame_parallel/valid_eventgcd.py`.
