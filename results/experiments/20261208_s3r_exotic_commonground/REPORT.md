# H1-468 · COMMONGROUND : la perte d’un niveau commun change presque toutes les coupes, sans gain

Exiger un niveau commun à toutes les bougies du fragment produit 2,72 coupures en moyenne par fenêtre, contre 0,009 en ne comparant que les voisines. Le nombre de coupures diffère dans 99,54 % des fenêtres ajustables ; le fragment encore ouvert a 3,78 heures d’âge en moyenne contre 15,93. Ce contraste structurel n’est pas à durée appariée.

| Bras sur 43 800 origines | Direction H+1 équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Intersection de toutes les bougies | 55,510 % | 0,245649 |
| Bougies voisines seules | 55,478 % | 0,245646 |
| Fourchettes permutées | 55,533 % | 0,245646 |
| Marges simples | 55,484 % | 0,245647 |

L’écart aux voisines est +0,032 point (IC apparié mensuel [−0,040 ; +0,110]). L’intersection n’améliore pas le témoin permuté et perd −0,204 point contre CUT (IC [−0,322 ; −0,091]). Cette frontière change réellement le découpage ; cela ne suffit pas pour améliorer la direction.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/commonground_h1.py), [agrégats](metrics.json). Deux répliques identiques ; exemple de chevauchements consécutifs sans niveau commun, contact inclusif, unité et futur vérifiés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/commonground_h1.py exotic468/a`. Réserve fermée ; pas de sortie par origine.
