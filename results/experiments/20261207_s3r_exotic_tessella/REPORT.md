# H1-182 · TESSELLA

**55,542 %** pour les rangs réétalonnés par volatilité contre **55,714 %** pour CUT. L'écart est de −0,173 point (IC apparié mensuel 95 % [−0,392 ; +0,057] point) ; aucune des cinq années devant CUT, ni devant les deux témoins spécifiques.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé, reconstruit | 55,714 % | 0,245642 |
| Valeurs CUT et indicatrices de régime | 55,696 % | 0,245650 |
| Rangs globaux et indicatrices | 55,581 % | 0,245901 |
| Rangs relatifs au régime | 55,542 % | 0,245890 |

2 288 décisions changent (5,22 % de masse équilibrée), assez en principe pour couvrir les 4,286 points jusqu'à 60 % sur cette cohorte, mais la qualité de ces changements ne suit pas. Le régime est déterminé sur des rendements clos et ses limites, comme les rangs et le décodeur, sont ajustées uniquement au TRAIN de chaque pli. Fixtures de séparation des rangs entre régimes, ex æquo et indépendance envers les autres entrées de score. CUT et replay bit à bit, réserves intactes et aucun détail individuel publié.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_182_TESSELLA.md) · [Code](../../../research/s3r_exotic/tessella.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.tessella --manifest input-manifest.json --out exotic182`. Reconstituer auparavant CUT H1-54.
