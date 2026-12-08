# H1-457 · AGREEKERNEL : les interactions ne sauvent pas les paires intercalées

[INTERLACE](../20261208_s3r_exotic_interlace/REPORT.md) découpe les dernières bougies en deux fils. Ce cycle garde le même découpage et ajoute 16 produits entre le contexte historique et la clause terminale, pour permettre au modèle de réagir différemment à une même clause selon son contexte. Le témoin utilise des moyennes vieilles de sept jours pour les seuls produits. Même couverture et 42 360 fenêtres ajustables pour les trois candidats, évaluation complète sur 43 800 origines.

| Bras | Direction H+1 équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Produits contemporains | 55,549 % | 0,245580 |
| Produits avec contexte retardé | 55,565 % | 0,245581 |
| INTERLACE additif, même masque | 55,554 % | 0,245581 |

Les interactions n’améliorent ni la direction contre le linéaire (−0,005 point ; IC apparié mensuel [−0,074 ; +0,064]), ni le témoin retardé. Le Brier est légèrement meilleur que CUT, mais quasi identique aux deux témoins. Le contraste de direction contre CUT est −0,165 point (IC [−0,328 ; −0,012]).

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/agreekernel_h1.py), [agrégats](metrics.json). Deux répliques identiques ; interaction synthétique et jointure horaire exacte vers le passé vérifiées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/agreekernel_h1.py exotic457/a`. Réserve fermée ; pas de sortie par origine.
