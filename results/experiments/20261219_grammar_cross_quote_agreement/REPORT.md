# H+1 : l’accord euro/dollar donne un petit gain non confirmé
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](aggregate.json). Deux paires Bitstamp alignées, 2 128 origines TRAIN T1 2018 et **2 152 heures DEV communes** T2 2018. La cible reste le prochain signe BTC/USD ; les 2 152 labels du DEV correspondent à la banque. L’euro est une entrée, pas un remplacement de l’étiquette. Les 31 premières origines de chaque trimestre nécessitant un passé hors tranche et les clôtures exactement à la frontière suivante ne sont pas analysées.

| Bras | Balanced accuracy |
|---|---:|
| Persistance USD | 42,88 % |
| Contenu BTC/USD seul | 55,41 % |
| + accord des signes sur 1/3/6 h | 56,30 % |
| + accord avec l’EUR retardé de 24 h | 55,27 % |

Le point est ~**+0,89** contre USD et +1,02 point contre le retard, mais les bornes inférieures sont respectivement **−0,79 et −0,59 point**. Contre USD : 279 corrections, 258 dégradations ; 537 décisions changent au total. Le signe commun non nul est présent sur 1 825, 1 931 et 1 981 heures selon l’horizon utilisé, sans abstention. **Ne pas promouvoir ni régler les horizons sur ce lot.** Le test ne distingue pas un effet de l’euro de différences entre les deux carnets d’ordres ou arrondis et ne qualifie pas la réception historique. Aucun CUT causal revendiqué sur ces dates, aucune lecture de la réserve.

Rejeu en un fil BLAS/OMP/MKL : `python run.py DOSSIER_USD DOSSIER_EUR BANQUE_H1_GELÉE.npz` ; deux sorties identiques et cinq comparaisons synthétiques passent.
