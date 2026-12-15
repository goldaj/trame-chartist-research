# WORLD · Retirer la composante linéaire EUR ne rend pas le dollar prédictif

| Direction de la prochaine observation EUR/USD | 2020 (250 dates) | 2021 (244 dates) |
|---|---:|---:|
| EUR/USD seul | 50,67 % | 43,27 % |
| + dollar large brut | 49,72 % | 42,83 % |
| + dollar résiduel après projection | 50,14 % | 42,83 % |
| + résidu retardé | 51,10 % | 42,89 % |

Retirer la composante EUR sur 228 origines TRAIN ne révèle aucun gain. En 2021 les deux bras courant brut/résiduel égalent leur BA, mais pas leurs corrections (9/10 contre 10/11), et restent sous l'EUR seul. Les IC des écarts couvrent zéro. Le dollar résiduel n'est pas un indice indépendant de l’euro; on a retiré seulement la composante linéaire sur le train. Délai de 14 jours commun, observation Fed/FRED et non prix négociable ; les résultats ne valent pas comme signal de marché à cette heure.

[Protocole](PROTOCOL.md) fixé à `48549ab44320a44073ae4a5bc694b61260ed0cf8`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DEXUSEU_CSV DTWEXBGS_CSV`. Garde d'âge, mutation et orthogonalité sur TRAIN passées, aucune période réservée ouverte.