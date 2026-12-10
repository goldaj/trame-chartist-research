# VALID · Stabilité annuelle du PGCD global

Sur les sorties inchangées de H1-1024, le témoin PGCD dépassait légèrement CUT. Les intervalles appariés par mois recouvrent zéro :

| Comparaison | TRAIN long, points (IC95 %) | TRAIN court, points (IC95 %) |
|---|---:|---:|
| Face à CUT | +0,038 [−0,041 ; +0,117] | +0,045 [−0,041 ; +0,137] |
| Face aux seules marginales | +0,025 [−0,037 ; +0,088] | +0,055 [−0,009 ; +0,124] |

Avec le TRAIN long, 4 années sur 5 améliorent CUT, et le TRAIN court en améliore 5 sur 5. Mais en 2021 le PGCD fait moins bien que les marginales pour **les deux TRAIN** (−0,054 et −0,041 point). La lecture annuelle n’est pas une validation ; c’est toujours la même période et ce témoin a été repéré après lecture des résultats. L'étape utile est le témoin apparié de durée/densité, pas une promotion ni une recherche de seuil.

Aucun nouvel entraînement, aucune réserve. Deux sorties identiques. Rejouer après H1-1024 : `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/valid_nobeat_year.py /tmp/trame-h1-1024/private_predictions.npz`.
