# H1-168 · THINWICK

Sur 43 800 origines, **55,681 %** pour les mèches par régime de volume, contre **55,714 %** pour CUT (IC apparié mensuel 95 % de l'écart [-0,130 ; 0,063] point). 2 année(s) devant CUT et 482 décisions modifiées. Aucun gain robuste selon le protocole.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé, reconstruit | 55,714 % | 0,245642 |
| Mèches par régime de volume | 55,681 % | 0,245650 |
| Volumes retournés | 55,685 % | 0,245646 |
| Deux demi-heures | 55,677 % | 0,245643 |

43800 jointures satisfont les règles préspécifiées. La fixture montre que permuter les volumes peut changer le signal sous les mêmes mèches. Tests d'échelle, mutation future et anatomie mal formée. Replay bit à bit, aucune réserve ni détail individuel publié.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_168_THINWICK.md) · [Code](../../../research/s3r_exotic/thinwick.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.thinwick --manifest input-manifest.json --out exotic168`. Reconstituer auparavant CUT H1-54.
