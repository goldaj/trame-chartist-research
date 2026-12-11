# D1-1180 · Coupure isotone créée par fusion à J+1

**Pas de score du candidat** : 17 fermetures TRAIN long, 8 court, 18 étendu, dessous du minimum 40. 18 fermetures sur 1 826 origines (0,99 %), 2 / 3 / 13 à 6/7/8. TWIN **54,521 %** est la sortie inchangée. Le témoin d'extrêmes discordants sans exiger une coupure du total (702 cas TRAIN long) obtient 53,690 %, total seul 53,512 %, absence dans seulement une composante 53,148 %.

Port de H1-1281, sans entrée canonique nouvelle. Précontrôle UTC sur trois dates et bougie manquante, deux sorties identiques. `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python research/token_grammar/isotone_fusion_break_d1_1180.py sortie`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/isotone_fusion_break_d1_1180.py). Pas d’accès à la réserve.
