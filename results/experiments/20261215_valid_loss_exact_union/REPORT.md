# BTC J+1 : trois pertes, presque les mêmes jours réparés

Après rejeu exact des scores, des Brier et des bascules, l'oracle choisissant librement par jour entre TWIN et les trois correcteurs plafonne à **59,772 % en 2020**, **58,987 % en 2021** et **59,501 % sur les 731 jours groupés**. Même en connaissant l’avenir, ce menu ne permet donc pas d’atteindre 60 %. Les 65 % obtenus précédemment étaient une borne sans connaissance des recouvrements.

| Période | Réparations (union) | Réparations communes aux trois | Exclusives à une variante | Réparations nouvelles nécessaires au mieux |
|---|---:|---:|---:|---:|
| 2020, 366 jours | 11 | 9 | 1 | 1 |
| 2021, 365 jours | 12 | 11 | 1 | 4 |
| 2020–21 ensemble | 23 | 20 | 2 | 4 |

La perte logistique ordinaire n'apporte aucune réparation exclusive, la perte équilibrée une en 2021, le ridge une en 2020. Les correcteurs changent surtout la manière de traiter les mêmes cas, pas l’ensemble des erreurs accessibles. **Ne pas entraîner un routeur visant les 60 % sur ce menu seul.** Ajouter une famille qui corrige des dates réellement nouvelles, puis mesurer son recouvrement. Ce résultat n'écarte pas l’atlas plus large et ne constitue pas un score prédictif.

Le contrôle UTC local a réussi. Le premier précontrôle d'instrumentation observait les valeurs résiduelles de l'année précédente avant actualisation ; il a été repris et le code vérifie désormais cohortes, nombres de cas et de réparations par méthode avant affichage. Les scripts épinglés ne sont pas modifiés ; trace de rejeu sur des compteurs agrégés seulement. Aucune réserve ni date individuelle. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · depuis le miroir de calcul `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <offset/check.py> <amplitude/check.py> <phase/check.py> <offset/metrics.json> <bornes/metrics.json>`.
