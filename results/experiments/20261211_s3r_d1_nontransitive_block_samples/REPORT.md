# D1-1181 · Cycle de trois distributions à J+1

**Pas de score du candidat** : deux fermetures TRAIN long, une court, deux étendu, dessous du minimum 40. 4 fermetures sur 1 826 origines (0,22 %), deux à 9 et deux à 12. TWIN **54,521 %** est la sortie inchangée. Même le contrôle de paires alignées n’a que 20 fermetures TRAIN long ; le contraste alphabétique observé en synthétique ne se traduit pas par un support ajustable. L’histogramme seul atteint 53,444 %, la fenêtre fixe 53,758 %.

Port de H1-1282, sans entrée canonique nouvelle. Précontrôle UTC sur trois dates et bougie manquante, deux sorties identiques. `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/nontransitive_block_samples_d1_1181.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/nontransitive_block_samples_d1_1181.py). Pas d’accès à la réserve.
