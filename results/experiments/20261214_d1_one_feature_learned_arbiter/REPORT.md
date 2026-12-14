# J+1 : choisir un modèle selon les désaccords séparés dans le temps

Experts ajustés sur **349 jours de 2018**, puis gelés ; l’arbitre ne voit que **44 désaccords de 2019** et l’écart de distance des deux experts à leur seuil. Sur 2020/21 (730/730 jours couverts), désaccords bruts : 72, verdicts changés vs le croisé : 0 par l’arbitre appris, 31 pour le témoin de confiance. La moyenne peut changer la calibration même quand les experts sont d’accord ; le choix appris conserve le croisé tout le reste du temps.

| Bras | 2020 | 2021 | 2020–21 | Corrigées / ajoutées | Brier | Borne à 5 % du gain (points) |
|---|---:|---:|---:|---:|---:|---:|
| TWIN | 56.696 % | 55.838 % | 56.403 % | 0 / 0 | 0.24645 | 0.00 |
| implied | 55.513 % | 50.012 % | 52.939 % | 59 / 82 | 0.24688 | -6.05 |
| native | 53.565 % | 50.991 % | 52.338 % | 67 / 92 | 0.24748 | -6.79 |
| average | 55.896 % | 50.257 % | 53.241 % | 62 / 82 | 0.24711 | -6.29 |
| confidence | 55.896 % | 50.257 % | 53.241 % | 62 / 82 | 0.24683 | -6.29 |
| learned | 55.513 % | 50.012 % | 52.939 % | 59 / 82 | 0.24688 | -6.05 |

Pas de réentraînement du classifieur ou des experts après 2019. Les scores sur ces années déjà explorées ne confirment pas un résultat hors campagne. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json). Réserve fermée.
