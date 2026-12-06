# H1-163 · ODDSINDEX

**La dynamique des prévisions passées ne bat pas CUT.** Sur 43 800 origines, **55,710 %** contre **55,714 %** (−0,004 point ; IC mensuel apparié 95 % [−0,035 ; +0,032]). Deux années devant CUT et 72 décisions modifiées. Les variantes sont ajustables sur 42 354 origines, avec la même couverture.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé | 55,714 % | 0,245642 |
| Dynamique de conviction | 55,710 % | 0,245643 |
| Historique retardé de 24 h | 55,697 % | 0,245636 |
| Conviction présente seule | 55,610 % | 0,245627 |

Contrairement à ERRORMEMORY, la signature ne prend pas l'erreur récemment vécue comme donnée : elle lit uniquement des prévisions déjà émises. Le décodage résiduel mensuel s'appuie sur le passé résolu et conserve le seuil CUT. Fixtures de séparation des contextes, horodatage incomplet et mutation future. Replay bit à bit, aucune réserve ni détail individuel publié.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_163_ODDSINDEX.md) · [Code](../../../research/s3r_exotic/oddsindex.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.oddsindex --out exotic163`. Reconstituer auparavant CUT H1-54.
