# H1-177 · FIRN

Sur 43 800 origines, **55,618 %** pour les couches de prix, contre **55,714 %** pour CUT (IC apparié mensuel 95 % de l'écart [-0,204 ; 0,015] point). Nombre d'années devant CUT : 1 ; 523 décisions modifiées. Aucun gain robuste selon le protocole.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé, reconstruit | 55,714 % | 0,245642 |
| Recouvrement et translation des bandes | 55,618 % | 0,245657 |
| Retours tournés | 55,556 % | 0,245591 |
| Étendue et retours terminaux | 55,613 % | 0,245655 |

Le recouvrement diffère du témoin circulaire sur 41321 origines à quatre points et 43364 à huit points. Les fixtures séparent deux chemins de même prix terminal, vérifient plat, échelle et mutation future. CUT et replay bit à bit. Aucun détail individuel publié, aucune réserve ouverte.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_177_FIRN.md) · [Code](../../../research/s3r_exotic/firn.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.firn --manifest input-manifest.json --out exotic177`. Reconstituer auparavant CUT H1-54.
