# H+1 : trois orientations ternaires ne battent pas CUT

Deux fenêtres de test de 8 759 origines horaires chacune ; CUT, même corpus et aucune ouverture de réserve. Le premier test porte sur 2020, le second sur 2021. Contrôle de causalité par troncature du flux au dernier point utilisé, et inversion exacte du signe sur la fixture.

| Variante | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,825 % | 53,813 % |
| Commun : stats, états et fréquence de transition | 56,584 % | 53,549 % |
| Circulations signées, pas 1, 2 et 4 | 56,615 % | 53,389 % |
| Même budget, valeurs absolues | 56,628 % | 53,525 % |
| Signées et absolues | 56,683 % | 53,435 % |

Le signé modifie 242 puis 243 décisions face à CUT (112/130 et 103/140 réparations/dégradations). Son écart à CUT de −0,210 puis −0,425 point donne des intervalles appariés par semaine de [−0,605 ; +0,156] et [−0,806 ; −0,050] point. Face au témoin non signé, le gain ne tient pas non plus. Le signé contribue donc à distinguer les fenêtres, mais sans contribution de prévision validée.

Rejouer au côté du pilote [visibilité](../20261215_h1_signed_haar_tree/REPORT.md) avec son script H1 archive et ses deux sources localement épinglées : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-H1-visibilité/check.py>`. [Métriques](metrics.json) et [protocole](PROTOCOL.md).