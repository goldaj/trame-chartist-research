# H1 — Le centre M1 figé ne bat pas le modèle horaire

| Bras | 2020 direction | 2021 direction |
|---|---:|---:|
| CUT local | **56,830 %** | 53,807 % |
| Mouvement de l’heure seul | 56,497 % | 53,846 % |
| Centre M1 pondéré, figé après 30 minutes | 56,208 % | 53,433 % |
| Centre M1 non pondéré, même horloge | 56,257 % | 53,864 % |
| Poids inversés dans la première demi-heure | 56,106 % | **54,093 %** |

Le token pondéré diffère du témoin à poids inversés sur **2 302 / 1 990** heures. Il répare/dégrade **358/411** puis **749/782** décisions et reste sous CUT et sous le centre simple les deux ans. Son Brier vaut 0,244946 / 0,248221 contre 0,244244 / 0,248220 pour CUT. Le témoin inversé améliore le score brut 2021 de 0,286 point, compatible avec zéro et inversé en 2020 : pas de raison de le choisir.

Actif sur 8 759 des 8 760 origines annuelles sur les mêmes données M1, repli CUT ailleurs. La première demi-heure définit le centre avant la seconde ; la cible est une heure future, pas un prix minute. Le centre vient de clôtures pondérées, pas du VWAP des transactions. Fixture d'unité et de chemins passés ; réponse apprise après clôture, réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
