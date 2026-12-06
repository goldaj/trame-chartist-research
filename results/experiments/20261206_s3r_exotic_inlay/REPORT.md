# H1-169 · INLAY

Sur 43 800 origines, **55,691 %** pour les coïncidences d'impulsions centrées, contre **55,714 %** pour CUT (IC apparié mensuel 95 % de l'écart [-0,054 ; 0,007] point). Nombre d'années devant CUT : 0 ; 50 décisions modifiées. Aucun gain robuste selon le protocole.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé, reconstruit | 55,714 % | 0,245642 |
| Coïncidences moins produit des marges | 55,691 % | 0,245639 |
| Couches agrégées décalées | 55,691 % | 0,245641 |
| Fréquences de coïncidence non centrées | 55,686 % | 0,245629 |

Les échelles partagent des retours et ne sont donc pas des preuves indépendantes. La fixture montre des marges égales avec deux niveaux d'alignement. Tests de prix plat, d'échelle et de mutation future, CUT et replay bit à bit. Aucun détail individuel publié, aucune réserve ouverte.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_169_INLAY.md) · [Code](../../../research/s3r_exotic/inlay.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.inlay --manifest input-manifest.json --out exotic169`. Reconstituer auparavant CUT H1-54.
