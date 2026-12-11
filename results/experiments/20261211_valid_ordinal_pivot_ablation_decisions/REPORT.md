# VALID · Renseigner la position du pivot change dix décisions horaires

À H+1, le token complet, ses ablations durée/longueur et l’histogramme changent tous **322 décisions** par rapport à CUT. Ce ne sont pourtant pas les mêmes : **10** divergences entre token complet et longueurs sans position, **8** entre durée et longueurs, **58** entre complet et histogramme. Complet contre longueurs : trois réparations exclusives contre une.

À J+1, la position change **7** décisions face aux longueurs, deux corrections exclusives contre zéro. Face à l’histogramme, le token complet échange six réparations contre six sur 23 décisions différentes. Les probabilités ne sont pas exactement identiques ; ces petits écarts n’établissent aucun gain face aux références. Ne pas traiter des ablations proches comme des candidats indépendants.

Deux relectures des sorties locales, aucun fit ni réserve. `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/valid_ordinal_pivot_ablation_decisions.py PRED_H1 PRED_D1`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).