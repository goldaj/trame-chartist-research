# D1-1177 · Alignements optimaux d’avances opposées

**Pas de score du candidat** : 19 fermetures TRAIN long, 12 court, 28 étendu, sous le plancher 40. 33 fermetures sur 1 826 origines (1,81 %), 13 à 6 et 20 à 8. TWIN **54,521 %** est la sortie inchangée, pas un score égal après entraînement. Le témoin ambiguïté sans gain obligatoire, ajustable avec 76 TRAIN long, obtient 53,368 %. Gain sans garde d’ambiguïté 54,080 %. Aucun gain.

Port de H1-1278, sans entrée canonique nouvelle. Précontrôle UTC sur trois dates et bougie manquante, deux sorties identiques. `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/warp_displacement_tie_d1_1177.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/warp_displacement_tie_d1_1177.py). Pas d’accès à la réserve.
