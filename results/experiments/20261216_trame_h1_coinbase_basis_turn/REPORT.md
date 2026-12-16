# BTC H+1 : l'écart Coinbase–Bitstamp ne donne pas de gain reproductible

| Même échantillon 2020–21 | 17 520 heures | 1 272 heures appariées |
|---|---:|---:|
| CUT | 55,308 % | 55,287 % |
| Bitstamp seul | 55,302 % | 55,195 % |
| Bitstamp + écart récent Coinbase | **55,313 %** | **55,352 %** |
| Bitstamp + écart retardé de 2 h | 55,290 % | 55,043 % |

Le modèle avec l'écart récent corrige quatre erreurs et en ajoute trois. Il bat CUT de **0,005 point** sur l'ensemble, ou **0,065 point** sur les heures appariées. Le signe du gain n'est pas répliqué en 2021 (53,806 % contre 53,807 %). Aucun résultat retenu ; sept bascules ne suffisent pas à établir un avantage. Les 16 248 origines sans les deux fenêtres conservent CUT et restent au dénominateur.

Les 20 captures Coinbase et les cinq fichiers minute Bitstamp sont épinglés par empreinte. Les deux places sont en USD, pas une comparaison USD/USDT. L'apprentissage utilise 1 908 heures historiques uniquement ; les features se terminent au minimum une heure avant la prévision. Il manque toujours la mesure des délais effectifs de réception. Réserve fermée ; pas de transfert ou de PnL.

[Protocole avant calcul](PROTOCOL.md), [code](run.py), [métriques](metrics.json), deux sorties identiques (SHA-256 1aa549a0869b8f8eb580d481f28ea2dd6dea8e2a9599e07647336ccaf61ce349). Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <répertoire-privé-du-panel>`.
