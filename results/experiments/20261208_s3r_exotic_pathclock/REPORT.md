# H1-521 PATHCLOCK
Apprendre une lecture d'un trajet de clôtures sur Bitstamp et réutiliser son décodeur sur Binance, avec une seule cible officielle Bitstamp. [Protocole](PROTOCOL.md) gelé avant calcul (`edc4410`), 43 800 origines, 37 614 admissibles et 36 583 ajustables. Dans cette même fenêtre horaire, les deux places diffèrent en moyenne de 0,0274 sur l'efficacité signée, de 0,0217 sur le centre temporel signé, de 0,0189 sur la distance close–médiane normalisée, et de 0,0514 sur le taux d'alternance. Le transfert modifie 93 directions par rapport à l'application locale du décodeur Bitstamp. Cela n'est pas une réplication indépendante : mêmes heures du même actif.

| Support à l'entraînement → prévision | Exactitude équilibrée | Brier |
|---|---:|---:|
| Bitstamp → Binance | 55,641 % | 0,245576 |
| Bitstamp → Bitstamp | 55,636 % | 0,245578 |
| Binance → Binance | 55,654 % | 0,245566 |
| Bitstamp → Binance retardé | 55,601 % | 0,245560 |
| CUT | 55,714 % | 0,245642 |

Écart face à CUT −0,073 point, IC mensuel 95 % [−0,167 ; +0,020]. Écart au décodeur local Bitstamp +0,005 point, IC [−0,057 ; +0,063]. Aucun gain établi, ni preuve d'équivalence ; objectif 60 % non atteint, réserve hors essai.

[Code](../../../research/token_grammar/pathclock_h1.py), [métriques et empreintes des archives](metrics.json). Fixtures : échelle, ordre, trou et futur. Deux exécutions CPU, fichiers de résultats et prévisions locales identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.pathclock_h1 exotic521/a
```
