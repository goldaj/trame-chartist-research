# J+1 — La concentration récente aide à choisir quand écouter DVOL, sur peu de cas
La règle préspécifiée n'utilise la fusion DVOL centrée que lorsque la concentration des 24 dernières variations horaires est dans le tiers supérieur appris sur TRAIN (85 jours). Contrôle UTC passé et 104 dates exactement identiques à l'audit précédent.

| Règle | Été (48 jours) | Automne (56 jours) | Ensemble (104 jours) | Réparées / dégradées |
|---|---:|---:|---:|---:|
| TWIN | 51,43 % | 57,14 % | 54,02 % | 0 / 0 |
| Fusion DVOL à toutes dates | 52,50 % | 55,36 % | 53,42 % | 8 / 8 |
| Concentration récente haute | **53,21 %** | **58,93 %** | **55,51 %** | **6 / 4** |
| Même règle, concentration retardée de 24 h | 53,93 % | 57,14 % | 54,91 % | 3 / 2 |
| Règle inverse (concentration non haute) | 50,71 % | 53,57 % | 51,93 % | 2 / 4 |

La règle récente se déclenche sur 43 dates mais ne change que **10** décisions. Le Brier combiné est 0,24797 contre 0,24875 (TWIN) et 0,25032 (retard). C'est une piste, pas une validation : la fusion avait été repérée à l'aide de ces mêmes lots, et le témoin retardé fait mieux en direction en été. Ne pas retenir un gain robuste à partir de deux corrections nettes. À confronter à la suite chronologique sur les mêmes seuils, en gardant les bras retardé et inverse ; décembre n'offre pour l'instant qu'un petit support.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Tous les résultats](results.json).
