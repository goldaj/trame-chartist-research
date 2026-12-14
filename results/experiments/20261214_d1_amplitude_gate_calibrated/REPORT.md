# D1 : savoir qu'un mouvement sera grand ne suffit pas à en choisir le signe

Sur les **1 826 mêmes jours** de test, TWIN **54,521 %**. Risque de mouvement absolu ≥1 % : le modèle classifie avec AUC **0,570**, contre **0,624** pour la volatilité passée seule. Son Brier **0,21480** fait légèrement mieux que la fréquence constante d’apprentissage **0,21864**. Il apprend donc quelque chose sur l’amplitude, sans aider le routage de direction.

| Porte pour substituer le signe du même modèle à TWIN | Activations | Précision direction équilibrée | Réparations / dommages |
|---|---:|---:|---:|
| Toujours | 1 826 | 49,788 % | 357 / 464 |
| Risque d'amplitude appris | 900 | 52,669 % | 181 / 235 |
| Volatilité passée | 1 269 | 50,458 % | 251 / 340 |
| Confiance de direction | 437 | 53,603 % | 80 / 108 |
| **Amplitude future déjà connue** (témoin rétrospectif) | 1 258 | 50,441 % | 250 / 338 |

900 jours activés par le risque, soit 49,29 % des origines et non 25 % : le seuil défini sur 2016 ne conserve pas sa fréquence hors période. Parmi ces jours, 73,22 % sont de vrais grands mouvements ; il en capture 52,38 %. Même la porte avec l’amplitude future n’aide pas **ce décodeur de signe** : pour exploiter un bon signal de risque, il faut aussi une direction spécifique plus fiable que TWIN dans les cas activés. Aucun gain confirmé ni sélection de seuil après lecture.

FIT 2014–15 (727 dates), calibration 2016 (364), puis test 2017–21 ; purge aux frontières et trois fixtures UTC passées. Empreintes des huit archives dans `replay.py` ; agrégats dans [metrics.json](metrics.json). Aucune entrée au-delà de 23 h UTC du jour précédent l’origine, ni réserve ouverte.
