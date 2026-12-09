# H1-759 · WITNESSDIALECT — traduire la durée ne rétablit pas le transfert

La longueur peut être mesurée en heures ou comme percentile des longueurs déjà vues sur la même place pour la même phrase. Le second codage est calculé sans labels sur les 1 440 heures de TRAIN communes, avec lissage de 32 observations. La distance absolue moyenne entre places vaut 0,241 en percentiles et 0,190 en longueurs normalisées (les unités diffèrent, ces distances ne mesurent pas la même chose).

| Variante, cible Bitstamp commune | Exactitude équilibrée sur 36 639 heures | Brier |
|---|---:|---:|
| CUT | 56,154 % | 0,245158 |
| Percentile local selon phrase | 56,126 % | 0,245157 |
| Longueur brute /16 (H1-756) | 56,096 % | 0,245154 |
| Percentile local sans phrase | 56,129 % | 0,245159 |
| CDF Bitstamp des deux côtés | 56,129 % | 0,245157 |
| Sans longueur | 56,134 % | 0,245155 |

L'amélioration sur la longueur brute (+0,030 point, IC à 95 % par mois [−0,030 ; +0,086]) n'est pas établie. La traduction locale n'améliore ni les autres normalisations ni le retrait total du champ. 542 corrections, 552 dégradations ; 55,691 % contre CUT 55,714 % sur les 43 800 origines, replis inclus. Le bras sans longueur omet la coordonnée constante ; le centrage Ridge l'aurait de toute façon annulée.

Fixture de rang relatif et invariance du CDF face à un changement hors TRAIN vérifiées ; deux replays identiques. Empreintes du code et des sources Bitstamp et Binance dans `metrics.json`. Même marché sous-jacent et dates : pas une réplication temporelle indépendante. Aucune réserve ni ordre.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.witnessdialect_h1_759 exotic759/a
python -m research.token_grammar.witnessdialect_h1_759 exotic759/b
cmp exotic759/{a,b}/metrics.json
cmp exotic759/{a,b}/private_predictions.npz
```
