# WORLD · Le bulletin USDA de Thanksgiving conserve le fret ; le suivant laisse deux routes vides

Audit de la table hebdomadaire des indices de transport des céréales (base 2000 = 100), et non des tables trimestrielles sur les coûts par cargaison ni des tonnages d’écluses.

| Semaine de référence | Camion | Train unitaire | Train-navette | Barge Illinois | Océan Golfe | Océan Pacifique | Édition attestée |
|---|---:|---:|---:|---:|---:|---:|---|
| 18 novembre 2020 | 164 | 288 | 223 | 286 | 184 | 161 | [19 novembre](https://www.ams.usda.gov/sites/default/files/media/GTR11192020.pdf) |
| 25 novembre 2020 | 165 | 288 | 221 | 257 | 186 | 163 | [26 novembre](https://www.ams.usda.gov/sites/default/files/media/GTR11262020.pdf) |
| 2 décembre 2020 | 168 | 288 | 223 | 258 | n.d. | n.d. | [3 décembre](https://www.ams.usda.gov/sites/default/files/media/GTR12032020.pdf) |

Les six valeurs communes sont stables à l’identique quand elles sont reprises dans l’édition suivante. Le premier mouvement du coût de barge vaut **−10,14 %** (286→257), quand les deux routes océan montent d’environ 1,09 et 1,24 %. Dans l’édition suivante, camion et barge remontent, mais le mouvement des deux routes océaniques n’est pas observé. Ne jamais convertir `n/a` en zéro, en signe négatif ou en stabilité. La couche texte du PDF montre en outre des artefacts dans les cellules de variation : recalculer les variations depuis les niveaux valides, pas depuis ces textes.

L’[archive USDA 2020](https://www.ams.usda.gov/services/transportation-analysis/gtr/archive-2020) confirme les éditions du 26 novembre, date de Thanksgiving, et du 3 décembre. La cause des deux valeurs manquantes et l’heure de diffusion ne sont pas établies. La date de fin de semaine est distincte de l’édition ; pour l’admission prudente des mesures documentées par cette édition, utiliser respectivement 20 novembre, 27 novembre et 4 décembre à 00h UTC. Ce jalon est conservateur, pas une mesure de la réception ni la preuve d’absence de publication ailleurs. Prochaine vérification : compter les champs manquants de la route océan sur davantage d’éditions originales avant de proposer un test BTC. Aucun fit ni réserve.
