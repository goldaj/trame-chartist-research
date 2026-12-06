# H1-171 · CROSSCUT-H1

Sur 43 800 origines, **55,658 %** pour les 275 champs, contre **55,714 %** pour CUT (IC apparié mensuel 95 % de l'écart [-0,261 ; 0,144] point). Nombre d'années devant CUT : 2 ; 2252 décisions modifiées. Aucun gain robuste selon le protocole.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé, 22 champs, reconstruit | 55,714 % | 0,245642 |
| 44 champs, avec carrés seulement | 55,557 % | 0,245677 |
| 275 champs, croisements à 24 h | 55,615 % | 0,245681 |
| 275 champs, croisements simultanés | 55,658 % | 0,245651 |

Masse pondérée des décisions qui changent : 5,138 %, borne de la différence absolue de précision équilibrée sur ces décisions. Fixture XOR, contrôle de jointure temporelle, gel du TRAIN et réexécution bit à bit. Aucun détail individuel publié, aucune réserve ouverte.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_171_CROSSCUT.md) · [Code](../../../research/s3r_exotic/crosscut.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.crosscut --manifest input-manifest.json --out exotic171`. Reconstituer auparavant CUT H1-54.
