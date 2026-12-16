# VALID — Les jours où TWIN hésite le plus ne suffisent pas à atteindre 60 %

| Zone où le mode conditionnel peut remplacer TWIN | Oracle 2020 | Oracle 2021 | Décision aveugle 2020 | Décision aveugle 2021 |
|---|---:|---:|---:|---:|
| Premier quartile, TWIN le moins confiant | 60,332 % | 57,623 % | 55,079 % | 53,278 % |
| Deuxième quartile seul | 60,029 % | 60,124 % | 55,592 % | 56,567 % |
| Troisième quartile seul | 59,858 % | 57,918 % | 55,810 % | 56,313 % |
| Quatrième quartile seul | 57,534 % | 56,540 % | 55,875 % | 56,006 % |
| Moitié la moins confiante | 63,709 % | 62,050 % | 54,019 % | 54,147 % |
| TWIN, toutes origines | 56,652 % | 55,698 % | 56,652 % | 55,698 % |

Le seul quartile avec un plafond au-dessus de 60 % dans les deux lots est le **deuxième**. Il faudrait réussir **les 11 corrections sur 11 en 2020 et les 16 sur 16 en 2021, sans aucune nouvelle erreur**, car la marge en points est inférieure au coût d’une seule erreur. Le premier quartile n’offre même pas assez de corrections possibles en 2021. Élargir à la moitié améliore le plafond mais reste sous TWIN quand on suit le mode sans autre information.

Quartiles formés sur TRAIN uniquement, avant les scores. La comparaison de quatre bandes est descriptive et n'est pas une nouvelle règle. Précontrôle UTC, scores TWIN et modal reproduits, réserve fermée. `PYTHONPATH=. python check.py frozen_loader.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
