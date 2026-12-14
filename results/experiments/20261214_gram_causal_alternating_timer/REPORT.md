# GRAM · Le découpage par événements n’aide que s’il dispose d’assez d’états

Sur 35 000 trajectoires TEST indépendantes, une alternance synthétique à périodes cachées, avec 5 % de faux signes visibles :

| Code | Tempo stable | Tempo redessiné à chaque segment |
|---|---:|---:|
| Dernier signe | 70,85 % | 72,49 % |
| Signe + histogramme récent | 78,71 % | 82,47 % |
| Cinq signes espacés, 32 états | **91,90 %** | **83,69 %** |
| Événements plafonnés à 32 états (22 occupés) | 84,00 % | 74,27 % |
| Événements complets (460/518 états occupés) | 96,02 % | 84,97 % |
| Événements après permutation des signes | 50,07 % | 49,84 % |

Le parseur riche voit bien la cadence quand elle existe, mais il dispose de beaucoup plus d’états. À capacité nominale égale, le témoin fixe l’emporte. Le prochain contrôle doit inclure, par exemple, neuf signes à retards fixés (512 états théoriques) et un budget effectif comparable, avant d’attribuer l’écart au découpage. Le calendrier artificiel impose une structure répétitive ; aucun de ces chiffres ne vaut comme prédiction du BTC. `node run.js`.
