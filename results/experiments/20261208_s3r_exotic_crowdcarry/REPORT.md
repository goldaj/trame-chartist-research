# H1-501 CROWDCARRY — les surprises de financement ne renforcent pas le signal CFTC

L'écart ETH–BTC de taux réglé est comparé à ses six règlements précédents ; la surprise est croisée avec le changement de positions CME à levier. Les portes de disponibilité restent celles des expériences de source, +2 h après règlement et deux dates locales après édition CFTC. Sur 43 800 origines, **15 896** sont couvertes simultanément, **13 906** ajustables après minimum d'entraînement et embargo, issues de **85 rapports CFTC et 1 744 règlements**. Ces répétitions horaires ne sont pas des annonces indépendantes.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT | 55,7143 % | 0,245642 | 0 |
| Interaction | 55,6964 % | 0,245647 | 142 |
| Fusion additive | 55,6940 % | 0,245647 | 141 |
| Positionnement seul (+ âges) | 55,7009 % | 0,245643 | 104 |
| Financement seul (+ âges) | 55,6917 % | 0,245647 | 140 |
| Règlement de financement précédent | 55,6780 % | 0,245646 | 148 |
| Âges seuls | 55,7030 % | 0,245643 | 103 |

Le produit change **une décision** par rapport à la fusion additive. Écart face à CUT −0,0179 point, IC mensuel à 95 % [−0,0846 ; +0,0417]. Pas de gain établi ni en direction ni en Brier ; le prochain symbole n’est pas évalué.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/crowdcarry_h1.py). Tests : décalage d'une heure avant disponibilité, mutation d'un règlement futur, labels hors TRAIN. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/crowdcarry_h1.py exotic501/a
```
