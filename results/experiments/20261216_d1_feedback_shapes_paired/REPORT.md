# J+1 — Le retour immédiat change l’effet selon la grammaire et l’année

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Pression immédiat (déjà publié) | 60,260 % | 51,417 % |
| Pression, délai 7 j | 60,346 % | 52,780 % |
| Pression, figé | 56,996 % | 53,616 % |
| Sous-séquence immédiat | 56,020 % | 56,097 % |
| Sous-séquence, délai 7 j | 56,106 % | 55,001 % |
| Sous-séquence, figé | 52,296 % | 52,962 % |

Le retour immédiat améliore le Brier face à la version figée sur les deux grammaires en 2020, avec intervalles appariés par mois au-dessus de zéro, pas sur les deux en 2021. Face au simple retard de sept jours, aucun gain directionnel stable : pression perd les deux années, sous-séquence gagne en 2021 seulement, incertitude sur tous ces écarts. La pression retardée dépasse 60 % sur le **même lot exploratoire 2020**, avec 49 réparations et 41 dégradations (contre 50/42 immédiat), +0,086 point par rapport à la version immédiate, IC apparié [−1,359 ; +1,274]. Elle perd face à TWIN l’année suivante de 2,917 points. **Aucune réplication indépendante ; variante gelée, non promue.**

Précontrôle UTC sur trois dates et mutation de labels après origine (tout futur du test sans effet pour le figé) réussis. Rejouer `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py pression.py ordinal.py parent.py loader.py` depuis racine des données gelées avec chemins adaptés. Parents épinglés dans le code. Rien dans la réserve.