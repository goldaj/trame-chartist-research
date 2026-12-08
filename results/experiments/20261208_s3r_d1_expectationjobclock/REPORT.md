# D1-581 EXPECTATIONJOBCLOCK — deux horloges, deux questions

Les 36 éditions d’anticipations des ménages (SCE) et 36 éditions d’emploi JOLTS peuvent se combiner **en traitant la seconde comme un état déjà connu**, mais pas en exigeant deux annonces nouvelles et des épisodes complets.

| Grille autour de l’annonce | H+1 | J+1 |
|---|---:|---:|
| SCE nouvelle + dernière JOLTS | 1 368 h / 19 épisodes | 114 j / 19 épisodes |
| JOLTS nouvelle + dernière SCE | 1 440 h / 20 épisodes | 114 j / 19 épisodes |
| Fenêtres des deux annonces simultanément ouvertes | 979 h brutes ; 0 ajustable | 107 j bruts ; 0 ajustable |

Les deux premières lignes passent le filtre calendaire sur 2020 et 2021, pas la troisième : zéro épisode complet à H+1, 11 à J+1 avant les 15 nécessaires à TRAIN. Sur les fenêtres brutes, la statistique d’appui a un âge médian d’environ 6,9 jours à H+1 quand on part de SCE et 4,7 jours quand on part de JOLTS. L’autre édition change pendant respectivement 11 et 5 fenêtres horaires, donc une jointure à l’entrée du bloc n’est pas équivalente à une jointure par heure. Dans les fenêtres SCE, les mois de référence des deux sources ne coïncident jamais.

Il y a 11 portes au même jour UTC, mais aucune porte à la même heure : la borne SCE est prudente, et ceci ne renseigne pas sur l’heure effective de la publication. Des effectifs répétés ne sont pas autant d’annonces indépendantes. La conclusion porte sur la faisabilité : pour tester le mélange, considérer des effets séquentiels, isoler les deux signaux et garder les témoins appariés par politique. Aucune courbe lue, aucun fit, aucune réserve.

[Préparation SCE](../20261208_s3r_d1_expectationready/REPORT.md), [premières JOLTS](../20261208_s3r_exotic_jobflowfull/REPORT.md), [protocole](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/expectationjobclock_d1.py). Deux replays exacts : `PYTHONPATH=$PWD python research/token_grammar/expectationjobclock_d1.py`.
