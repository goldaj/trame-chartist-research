# D1-1184 · Deux réparations rythmiques disjointes à J+1

**Pas d’ajustement principal** : 35 fermetures TRAIN long, 13 court, sous le seuil 40. 43 fermetures sur 1 826 origines (2,35 %), 30 / 7 / 6 à 6/7/8 lettres. TRAIN étendu atteint exactement 40, score **53,843 %** contre **54,521 %** TWIN. Égalité de coût seule 53,826 %, modifications forcées et modèles uniques 53,605 %. Aucun gain sur l’horizon quotidien.

Port de H1-1285, sans entrée canonique nouvelle. Précontrôle UTC sur trois dates et bougie manquante, deux sorties identiques. `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/periodic_repair_disjoint_d1_1184.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/periodic_repair_disjoint_d1_1184.py). Pas d’accès à la réserve.
