# Un trou n'interdit pas toujours de publier le prochain token

Un token est publié seulement si son début, sa fin et son signe sont identiques dans **tous** les remplissages admissibles du préfixe reçu. Sur **1 664** flux de sept signes, **11 648** contrôles n'ont détecté aucune révision ni aucun écart à la référence sans trous.

| Trou | Flux | Tokens vrais sans trou | Attente stricte | Préfixe certifié | Flux gagnants | Erreurs d'imputation +1 |
|---|---:|---:|---:|---:|---:|---:|
| Un signe | 896 | 2 016 | 804 | 924 | 108 | 552 / 2 068 |
| Deux signes | 768 | 1 728 | 544 | 576 | 32 | 825 / 1 876 |

Pour un seul trou, certification et attente livrent respectivement 45,83 % et 39,88 % des tokens propres. Dans 64 flux par largeur de trou, la **première frontière** est commune aux possibilités, mais le premier token complet reste indécidable. Ne pas traiter la certitude sur l'heure du découpage comme une certitude sur son contenu.

Reproduction : `node fixture.cjs`. Un vrai rejeu exige un contrat de séquence fiable et des bornes d'effacement attestées. Le comptage d'erreurs d'imputation est par rang de token ; un mauvais découpage peut en déplacer plusieurs. L’énumération est exponentielle dans la taille du trou ; une machine à états fusionnés serait préférable pour de longues lacunes. Aucun test de marché, ni score directionnel.
