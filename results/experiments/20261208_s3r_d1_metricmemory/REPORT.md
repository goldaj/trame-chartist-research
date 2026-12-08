# D1-526 · METRICMEMORY

À huit champs chartistes identiques, le décodeur donne plus de poids aux analogues proches. La distance complète tient compte des corrélations entre champs, apprises sur TRAIN seulement. Témoins : corrélations ignorées, distance simple, poids uniformes, Ridge. La notion de proximité reste large : le poids effectif correspond à 93,7 % des cas TRAIN à la médiane (90,5 % en euclidien).

**52,972 %** contre 54,521 % TWIN, 53,097 % Ridge, 53,226 % poids uniformes, 53,150 % euclidien et 52,777 % diagonale. Seules 12 décisions changent contre la diagonale, 31 contre les poids uniformes. Le gain +0,195 point sur la diagonale n’est pas établi (IC95 [−0,132 ; +0,531]) et le Brier est moins bon que les témoins. Cela ne conclut pas sur des noyaux beaucoup plus locaux, qui n’ont pas été sélectionnés à partir de ce lot.

Fixture de géométrie TRAIN et deux replays identiques, empreintes dans les métriques ; prédictions individuelles privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.metricmemory_d1 daily526/a`. Réserve fermée. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/metricmemory_d1.py)
