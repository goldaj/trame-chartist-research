# H1-157 · RESERVOIR

**La mémoire récurrente fixe ne bat pas CUT, même à 64 champs effectifs.** Le meilleur des trois formats (16 champs) atteint **55,40 % contre 55,71 %** pour CUT (−0,31 point ; IC apparié mensuel 95 % [−0,58 ; −0,06]). L'ordre des événements change le token en fixture, mais le témoin qui permute les événements historiques fait légèrement mieux à chaque largeur.

| Champs ajoutés | Récurrence non linéaire | Même ordre permuté | Récurrence linéaire |
|---:|---:|---:|---:|
| 4 | 55,28 % | 55,60 % | 55,51 % |
| 16 | 55,40 % | 55,60 % | 55,36 % |
| 64 | 55,28 % | 55,55 % | 55,40 % |

Le nombre de décisions modifiées est 3 821 / 2 483 / 3 777 selon la largeur. L'automate non linéaire réalise 4, 16 et 64 dimensions de rang effectif avant décodage. Le témoin linéaire à 64 est limité à 40 : deux entrées à chacun de 20 pas, combinées linéairement, ne peuvent produire plus de 40 directions indépendantes avant standardisation. Le témoin non linéaire réordonné garde bien le rang 64. Aucun gain ni de largeur ni d'ordre établi. Ici, les matrices récurrentes sont gelées, et seul le décodeur est entraîné : cela ne tranche pas la performance d'un réseau dont on entraînerait aussi les états.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_157_RESERVOIR.md) · [Code](../../../research/s3r_exotic/reservoir.py) · [Agrégats](metrics.json). Fixtures ordre, échelle, normalisation TRAIN et causalité passées ; CUT reproduit au bit près, replay exact. Temps indicatifs des deux exécutions : 24,11 s et 22,96 s sur le CPU de travail, chargement des archives compris, pas un benchmark isolé par largeur. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.reservoir --manifest input-manifest.json --out exotic157`. Réserves intactes.
