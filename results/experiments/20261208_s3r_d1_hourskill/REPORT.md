# D1-380 · HOURSKILL : donner plus de poids aux heures historiquement justes n’aide pas J+1

Les quatre blocs UTC reçoivent des poids recalculés uniquement sur les cibles H+1 passées. Ils vont de 0,991 à 1,280 sur les plis. La moyenne pondérée des 24 votes change en moyenne de 0,0049 sur son échelle de −1 à +1, soit environ 0,25 point de part de votes. Les prévisions quotidiennes gardent toutes la même cible, 1 704 fenêtres ajustables sur 1 826 origines.

| Bras sur 1 826 jours | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Poids appris sur H+1 | 54,809 % | 0,247771 |
| Poids tournés d’un bloc | 54,809 % | 0,247764 |
| Vote horaire uniforme | 54,860 % | 0,247767 |

Le bras pondéré modifie 21 décisions et ne bat pas le vote uniforme (−0,051 point, IC apparié mensuel [−0,263 ; +0,125]), ni le témoin tourné. Son écart à TWIN (+0,288 point, IC [−0,214 ; +0,866]) reste exploratoire, et son Brier est moins bon. Ce n’est ni une mesure de la limite du transfert horaire, ni une validation de la moyenne uniforme.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/hourskill_d1.py), [agrégats](metrics.json). Deux répliques identiques ; labels futurs et trou dans les 24 heures contrôlés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/hourskill_d1.py daily380/a`. Réserve fermée ; pas de sortie par origine.
