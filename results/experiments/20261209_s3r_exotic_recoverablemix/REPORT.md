# H1-899 · RECOVERABLEMIX

**Quarante-cinq champs récupérables par token ne suffisent pas à mieux prédire.** Quatre blocs M1 distincts sont conservés sans perte, avec un masque pour chaque fragment ouvert. On ajoute le contexte de l’heure et des 24 dernières heures, puis les interactions entre blocs : même heure de fermeture, écart d’âge et produit des signes typés. « Même heure » désigne deux émissions dans la même fenêtre qui peuvent arriver à des minutes différentes.

| Représentation | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|
| TYPECAPTURE seul, meilleur bloc long | 55,713 % | 55,683 % |
| Les quatre blocs minute, 23 champs | 55,647 % | 55,508 % |
| Heure et 24 h seuls, 4 champs | 55,641 % | 55,584 % |
| Quatre blocs + autre échelle, 27 champs | 55,649 % | 55,383 % |
| Dédoublement des 27 champs, 54 en apparence | 55,649 % | 55,383 % |
| Token riche, 45 champs dont 18 interactions | 55,586 % | 55,380 % |
| Token riche, interactions décalées d’un jour | 55,496 % | 55,424 % |
| CUT gelé | 55,714 % | 55,714 % |

Les 43 800 origines sont communes, dont 5 022 heures où les quatre blocs ferment. L’écart du 45 champs long contre les 27 est −0,003 point (IC95 % par mois [−0,096 ; +0,091]), contre le témoin décalé −0,043 point [−0,144 ; +0,066]. Contre CUT : −0,334 point [−0,519 ; −0,157], le Brier monte de 0,245642 à 0,245706. Pour le TRAIN long, 35 020 heures sont admissibles ; la représentation riche change 1 382 décisions, sans amélioration. Le dédoublement ne fournit aucune information et n’altère aucune décision (erreur max de probabilités <4×10⁻¹⁵). Cela teste ces assemblages et cette tête linéaire, pas toutes les façons d’enrichir un token.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/recoverablemix_h1_899.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques ; extraction des blocs vérifiée à l'identique, entraînement et données en CPU mono-thread. Données individuelles privées, réserve 2022–26 fermée. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/recoverablemix_h1_899.py /tmp/trame-recoverablemix
```
