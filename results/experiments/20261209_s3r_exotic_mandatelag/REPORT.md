# H1-867 · MANDATELAG

Avec la même grammaire et les mêmes cibles, lire le bloc presque jusqu’au départ de l’heure ciblée change le résultat **sur les 4 843 cas où les trois versions ont effectivement émis**. Face à un bloc arrêté deux heures plus tôt, le bloc arrêté une minute avant gagne **0,551 point nominal**, IC 95 % par blocs mois [−0,157 ; +1,264]. Écart non établi ; le témoin dix minutes avant est légèrement devant sur ce support.

| Fins des blocs (avant l’heure cible) | Même sous-ensemble fermé | MONITOR complet, chacun sur ses fermetures |
|---|---:|---:|
| 1 minute | 55,286 % | 55,628 % |
| 10 minutes | 55,377 % | 55,662 % |
| 120 minutes | 54,735 % | 55,639 % |
| CUT | 55,005 % | 55,714 % |

Sur le MONITOR complet, ne pas s'arrêter deux heures avant ne fait donc pas mieux : −0,011 point pour 1 contre 120 minutes. Chaque version ferme approximativement dans 19 000 cas, mais l'intersection n'en contient que 4 843 ; un résultat conditionnel à trois fermetures ne s’applique pas à toute heure. TRAIN long compte 3 436 fermetures communes, court 1 691 ; le gain conditionnel nominal de −1 vs −120 passe de +0,377 à +0,551 point. En 1 minute l'heure de clôture n’est pas une preuve de l’heure de réception opérationnelle. La cible de direction BTC/USD et son prix de départ restent inchangés.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/mandatelag_h1_867.py). Deux sorties identiques (agrégats et prédictions privées). Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/mandatelag_h1_867.py local_mandatelag
```
