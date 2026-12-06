# H1-162 · PALISADE

**Les retours dans la bande des heures précédentes ne battent pas CUT.** Sur 43 800 origines, **55,592 %** contre **55,714 %** (−0,122 point ; IC mensuel apparié 95 % [−0,227 ; −0,015]). Aucune année devant CUT et 851 décisions modifiées. La signature est active : 11 564 origines comportent un retour par le haut et 10 853 par le bas, possiblement les deux.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé, reconstruit | 55,714 % | 0,245642 |
| Sorties et retours dans la bande | 55,592 % | 0,245624 |
| Retours récents décalés circulairement | 55,648 % | 0,245606 |
| Niveaux sans ordre des franchissements | 55,525 % | 0,245575 |

Une réduction descriptive de Brier n'implique pas que l'ordre soit utile. La fixture sépare deux trajectoires de niveaux triés identiques, et vérifie l'échelle, les bandes dégénérées et la mutation future. Replay bit à bit, aucune réserve ni détail individuel publié.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_162_PALISADE.md) · [Code](../../../research/s3r_exotic/palisade.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.palisade --manifest input-manifest.json --out exotic162`. Reconstituer auparavant CUT H1-54.
