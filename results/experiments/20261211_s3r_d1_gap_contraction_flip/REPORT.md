# D1-1183 · Contraction du silence à J+1

**Pas de score du candidat** : une fermeture TRAIN long, une court, trois étendu, dessous du minimum 40. 2 fermetures sur 1 826 origines (0,11 %), à 8 lettres. TWIN **54,521 %** est la sortie inchangée. Le témoin deux fusions et bords égaux compte 74 TRAIN long, mais score 53,089 %. Le témoin de changement non strict score 53,571 %. Aucun gain.

Port de H1-1284, sans entrée canonique nouvelle. Précontrôle UTC sur trois dates et bougie manquante, deux sorties identiques. `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/gap_contraction_flip_d1_1183.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/gap_contraction_flip_d1_1183.py). Pas d’accès à la réserve.
