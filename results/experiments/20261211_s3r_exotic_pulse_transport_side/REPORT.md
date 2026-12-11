# H1-1146 — Sens du conflit de transport

Deux rejeux identiques (métriques et prédictions privées). **30 038 clôtures, 3 327 fenêtres disjointes**, réparties en 12 402 à gauche, 10 199 mixtes et 7 437 à droite. Les frontières sont inchangées.

| Bras sur 43 800 origines | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Sens, correction globale | 55,640 % |
| Décalage précédent ou sens masqué, global | 55,640 % |
| Sens, correction aux seules clôtures | 55,685 % |
| Histogramme seul, aux clôtures | 55,681 % |
| Masqué ou décalage, aux clôtures | 55,678 % |

Global contre CUT : −0,075 point, IC par mois [−0,155 ; +0,014] point. L’orientation apporte environ +0,005 point brut face à l’histogramme local mais un Brier légèrement moins bon, et ne justifie pas de relance. Aucun passage à 60 %, aucun nouvel identifiant de grammaire.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/pulse_transport_side_h1_1146.py sortie`. Intervalles et empreintes dans les métriques ; réserve fermée.
