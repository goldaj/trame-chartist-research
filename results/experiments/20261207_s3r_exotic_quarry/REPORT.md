# H1-178 · QUARRY-H1

Sur 43 800 origines, **55,529 %** après sélection des signes de coefficients, contre **55,714 %** pour CUT (IC apparié mensuel 95 % de l'écart [-0,333 ; -0,038] point). Nombre d'années devant CUT : 0 ; 1066 décisions modifiées. Aucun gain robuste selon le protocole.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé, reconstruit | 55,714 % | 0,245642 |
| Accord de signe entre trois blocs | 55,529 % | 0,245695 |
| Même nombre, plus grosses amplitudes | 55,524 % | 0,245715 |
| Dernier tiers du TRAIN | 55,315 % | 0,246286 |

Champs retenus par pli (sur 22) : 14, 14, 15, 15, 15. Masse équilibrée de décisions modifiées : 2,435 %. La sélection n'utilise que le TRAIN ; les fixtures vérifient les régimes opposés, la constante et la mutation future. CUT et replay bit à bit. Aucun détail individuel publié, aucune réserve ouverte.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_178_QUARRY.md) · [Code](../../../research/s3r_exotic/quarry.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.quarry --manifest input-manifest.json --out exotic178`. Reconstituer auparavant CUT H1-54.
