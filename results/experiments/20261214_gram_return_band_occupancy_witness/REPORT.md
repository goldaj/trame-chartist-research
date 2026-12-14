# GRAM · Les tertiles dépassent la bande dessinée à la main

Même simulation de reconstruction d’un retour déjà survenu, 20 000 marches continues TEST. Les sept codages lisent les mêmes niveaux aux trois mêmes instants. En dehors du vieux signe, tous occupent **27/27** chaînes dans TRAIN, mais pas avec la même entropie.

| Témoin | Précision équilibrée propre | Bruitée | Entropie normalisée TRAIN |
|---|---:|---:|---:|
| Bande fixe | 73,47 % | 71,16 % | 0,830 |
| Bande dynamique (large d’abord) | 74,03 % | 71,64 % | 0,707 |
| Bande large à la deuxième lecture | 72,73 % | 71,20 % | 0,804 |
| Bande large à la dernière lecture | 73,54 % | 72,71 % | 0,836 |
| Tertiles TRAIN | **76,65 %** | **75,56 %** | 0,870 |
| Tiers symétrique TRAIN | 76,56 % | 75,48 % | 0,869 |

Le rappel bruité des tertiles atteint 80,48 %, contre 59,63 % pour la large d’abord. Mettre la bande large en dernier récupère encore plus de retours (87,55 %) mais fait perdre plus de spécificité. Le gain de la bande dynamique contre le signe était donc un témoin insuffisant. Les tertiles sont un bon témoin minimal, pas une preuve que leur entropie explique causalement le gain. Pas de prédiction BTC. `node run.js`.
