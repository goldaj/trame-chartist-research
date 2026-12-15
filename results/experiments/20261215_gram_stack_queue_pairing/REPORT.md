# GRAM · Deux appariements conservent plus de chemin que l’un ou l’autre seul

Sur 19 683 trajectoires synthétiques, pile et file terminent le **même nombre de paires aux mêmes dates**. Elles diffèrent par l'âge des paires résolues. On vérifie ici une propriété du passé, le sens relatif des deux derniers pas non nuls, en exigeant l'accord de tous les chemins de même représentation.

| Contenu à calendrier identique | Cas certifiés | Part |
|---|---:|---:|
| Clôtures et agrégats seuls | 7 929 | 40,28 % |
| File : résoudre les plus anciens d'abord | 16 119 | 81,89 % |
| Pile : résoudre les plus récents d'abord | 16 723 | 84,96 % |
| Les deux, sans l'association à la date | 18 117 | 92,04 % |
| Les deux, ordre et association conservés | 18 807 | 95,55 % |

**1 410** cas ne sont certifiés par aucun parseur seul mais le sont ensemble. Le passage des deux sacs aux deux suites conserve exactement la même information marginale et ajoute **690** certificats. Ces comparaisons n'affirment pas que le codage double a la même taille que le codage simple. Le test vérifie l'irrévocabilité sur chaque préfixe et ne postule pas qu'une unité encore ouverte est terminée. Les 95,55 % reconstruisent une propriété connue, pas la direction future. Pour passer au marché : budget de primitives identique, unité causale gelée en TRAIN, contrôle des deux sacs, et score H+1/J+1 plutôt qu'un score de reconstruction.
