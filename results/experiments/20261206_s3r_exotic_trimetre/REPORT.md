# H1-160 · TRIMETRE

**L'ordre des mouvements entre Bitstamp et Binance ne fait pas mieux que CUT.** Sur 43 800 origines, **55,703 %** contre **55,714 %** (−0,011 point, IC mensuel apparié 95 % [−0,057 ; +0,032]). Une année devant CUT et 161 décisions modifiées. La signature n'est pas nulle sur 13 176 origines appariées, mais aucun gain robuste.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé | 55,714 % | 0,245642 |
| Asymétrie des retards | 55,703 % | 0,245656 |
| Même asymétrie un jour plus tôt | 55,712 % | 0,245652 |
| Persistance sans orientation | 55,679 % | 0,245656 |

Les signes des rendements sont comparés sans traiter USD et USDT comme interchangeables en niveaux. Témoins appariés, repli sur CUT en l'absence de couverture ou de TRAIN suffisant. Les fixtures vérifient l'échange des places, l'exclusion de l'heure courante et les horodatages manquants. Une borne de fenêtre manquait dans la fixture initiale et a été corrigée avant lecture des données. Replays bit à bit, aucun détail par origine ni réserve ouverte.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_160_TRIMETRE.md) · [Code](../../../research/s3r_exotic/trimetre.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.trimetre --private crossvenue02 --out exotic160`. Cache vérifié XV02 et vecteur CUT H1-54 nécessaires.
