# H1-1151 — Perte d’un seul noyau, optima immobiles

Deux rejeux identiques, métriques et sorties privées. La fixture confirme les deux types de disparition et la symétrie du sens. Sur BTC, **3 385 clôtures**, dont 1 450 fenêtres disjointes au pas maximal ; 2 486 motifs TRAIN 2013–16. Le noyau déplacement disparaît seul 2 001 fois et le noyau vitesse 1 384 fois.

| Bras sur 43 800 origines | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Perte d’un seul noyau, global | 55,729 % |
| Type de noyau masqué, global | 55,738 % |
| Perte permissive, global | 55,698 % |
| Durée, global | 55,722 % |
| Perte d’un seul noyau, aux clôtures | 55,700 % |

Écart global contre CUT +0,014 point, IC par mois [−0,063 ; +0,089]. Le type de noyau perdu ne fournit pas de gain par rapport au masquage ; limiter les corrections aux clôtures ne bat pas CUT. Le nouveau découpage se déclenche effectivement, contrairement au premier prédicat synthétique, sans gain robuste à H+1.

Reproduction : `PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/silent_one_core_h1_1151.py sortie`. Réserve fermée.
