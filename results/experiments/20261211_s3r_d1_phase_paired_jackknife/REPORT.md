# D1-1171 · Deux temps et retrait de paire à J+1

**Pas de score du candidat** : 17 fermetures TRAIN long, 20 sur l’étendu, 7 sur le court, en dessous du plancher 40. 29 fermetures sur 1 826 origines (1,59 %), 17 à 6 lettres et 12 à 8. Le témoin sans la garde de stabilité reste sous le plancher (23 au TRAIN long). **TWIN 54,521 %** est donc la sortie inchangée, pas une égalité de performance entre deux modèles ajustés. L’histogramme seul (53,588 %) et la fermeture fixe (53,699 %) n’améliorent pas la référence.

Précontrôle UTC sur trois dates passé, deux exécutions identiques : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/phase_paired_jackknife_d1_1171.py sortie`. Port de H1-1272, pas de nouveau mécanisme canonique. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/phase_paired_jackknife_d1_1171.py). Réserve intacte.
