# BTC J+1 : 60,055 % en 2020 pour le volume signé seul, sans réplication

Le plan factoriel n’a modifié que la façon de coder deux colonnes. À neuf symboles, garder uniquement le **signe du volume** améliore le score du lot 2020. Les deux autres années ne répliquent pas ce résultat.

| BA BTC/USD lendemain | 2019, 365 j | 2020, 366 j | 2021, 365 j |
|---|---:|---:|---:|
| TWIN | 52,500 % | 56,652 % | 55,698 % |
| Neuf global | 52,285 % | 59,022 % | 55,684 % |
| Neuf, prix signé seul | 52,568 % | 59,259 % | 56,500 % |
| Neuf, volume signé seul | **51,704 %** | **60,055 %** | **55,684 %** |
| Neuf, deux signes | 51,720 % | 59,732 % | 56,513 % |
| Cinq, volume signé seul | 51,920 % | 57,988 % | 56,754 % |

Le point à **60,055 %** n'est ni global ni confirmé : sa borne basse unilatérale exploratoire 95 % est **57,089 %** en 2020, et les IC d’écart face à TWIN traversent zéro en 2019/2021. À neuf cases, l’effet combiné sur 2020 est moins bon de **0,560 point** que la somme des effets isolés : conserver les deux signes ne s’additionne pas. L’effet neuf-volume contre neuf-global sur 2020 vaut +1,033 point, IC [environ 0,001 ; +2,599], avec seulement **huit** directions différentes. Le Brier neuf-volume est meilleur que TWIN en 2020/21, pas 2019.

Le candidat exact `nine_vol` est gelé avec empreintes des trois TRAIN, de leur représentation et des coefficients par pli dans [les métriques](metrics.json), sans publier les poids. Ce gel facilite un audit ou une éventuelle nouvelle preuve préspécifiée, pas une promotion en production ou l'ouverture de la réserve. Les sorties historiques des bras déjà publiés sont reproduites, minuit UTC testé. Aucun score revendiqué hors périodes exploratoires. [Protocole](PROTOCOL.md) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py`.
