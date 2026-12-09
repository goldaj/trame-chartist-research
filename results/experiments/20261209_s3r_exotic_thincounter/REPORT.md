# H1-850 · THINCOUNTER

**La course opposée, longue mais légère en volume, ne bat pas CUT.** Trois courses signées sont closes et consécutives ; celle du milieu doit durer strictement plus longtemps que les autres, tout en cumulant moins de volume. Un zéro rompt la séquence, et la preuve de fin exige la barre suivante. Une fixture montre qu’à la quatrième minute le fragment est encore ouvert, alors que la cinquième constate la fin. Une course déjà en cours avant la fenêtre est censurée.

Sur **43 795 heures appariées**, 2017–21 : **6 515** fermetures à la minute (14,88 %, médiane 18 min), contre **235** à 5 min. La course centrale dure la moitié du mot à la médiane. TRAIN court **17 416 origines**, dont 831 fermetures ; long **34 619 origines**, dont 1 659 fermetures strictes. Les deux témoins simples ferment sur bien davantage de dates.

| Lecture | Fermetures | BA TRAIN court | BA TRAIN long |
|---|---:|---:|---:|
| CUT | — | 55,714 % | 55,714 % |
| Longue mais moins de volume, minute | 6515 | 55,710 % | 55,714 % |
| Plus longue seulement | 39434 | 55,686 % | 55,671 % |
| Plus faible volume seulement | 42024 | 55,747 % | 55,721 % |
| Longue mais moins de volume, cinq minutes | 235 | 55,705 % | 55,701 % |

Le modèle principal change **228 choix** sans gain : **−0,0004 point** face à CUT (IC apparié par mois [−0,061 ; +0,062]). Le témoin volume seul donne un pointage nominal légèrement meilleur en TRAIN court, mais le grand écart de couverture ne permet pas de l’attribuer au volume. Toutes les fenêtres invalides ou encore ouvertes restent sur CUT. Aucun prix ou résultat individuel publié, aucun ordre, réserve 2022–26 fermée ; or non testé.

[Protocole avant analyse](PROTOCOL.md), [code](../../../research/token_grammar/thincounter_h1_850.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/thincounter_h1_850.py <sortie>`.
