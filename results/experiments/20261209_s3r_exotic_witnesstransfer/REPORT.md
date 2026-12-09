# H1-756 · WITNESSTRANSFER — les mots se ressemblent davantage que leurs frontières

Phrase identique sur **72,22 %** des 36 639 heures communes ajustées ; longueur identique seulement **29,96 %** et token entier **3,17 %**. Bitstamp BTC/USD et Binance BTC/USDT conservent leurs données séparées, mais tous les scores ci-dessous prédisent **le même label Bitstamp**. Ce n'est pas une validation chronologique indépendante.

| Représentation apprise → testée | Exactitude équilibrée sur support commun | Brier |
|---|---:|---:|
| CUT | 56,154 % | 0,245158 |
| Bitstamp → Binance | 56,096 % | 0,245154 |
| Binance → Bitstamp | 56,087 % | 0,245161 |
| Binance → Binance | 56,043 % | 0,245153 |
| Bitstamp → Bitstamp | 56,194 % | 0,245125 |
| Bitstamp → Bitstamp, sans longueur | 56,143 % | 0,245136 |
| Bitstamp → Binance, sans longueur | 56,134 % | 0,245155 |

Le transfert principal corrige 509 décisions et en dégrade 530. Son écart à CUT (−0,058 point, IC 95 % apparié par mois [−0,232 ; +0,124]) n'établit aucun effet. Retirer la longueur réduit l'écart de façon non concluante. Le score complet avec replis est 55,666 % contre CUT 55,714 % sur 43 800 origines, dont 37 674 fenêtres communes avant embargo et prérequis d'historique. Aucun gain transporté ; ne pas promouvoir la longueur seule à partir du diagnostic nominal précédent.

Code et empreintes des 53 archives et de la référence dans les fichiers associés ; fixture et deux rejouements dont les sorties agrégées et privées sont identiques octet pour octet. Pas de nouvelle comparaison G1/G2/CX96 non appariée, pas de réserve lue.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.witnesstransfer_h1_756 exotic756/a
python -m research.token_grammar.witnesstransfer_h1_756 exotic756/b
cmp exotic756/{a,b}/metrics.json
cmp exotic756/{a,b}/private_predictions.npz
```
