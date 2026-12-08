# H1-460 · PARENTPATH : les liens plus locaux créent des arbres plus profonds, sans gain de direction

Rattacher une bougie au mouvement antérieur plus ample le plus proche donne une profondeur moyenne de 1,65, contre 0,79 si elle se rattache à l’extrême antérieur. Les deux règles gardent exactement 20,90 % de racines mais changent le parent de la dernière bougie dans 74,77 % des fenêtres ajustables. Le lien local encode donc une structure réellement différente.

| Bras sur 43 800 origines | Direction H+1 équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Ancêtre proche | 55,583 % | 0,245580 |
| Maximum antérieur | 55,595 % | 0,245591 |
| Ordre permuté | 55,597 % | 0,245571 |
| Marges simples | 55,579 % | 0,245567 |

Le lien local ne fait pas mieux que les marges (+0,004 point, IC apparié mensuel [−0,082 ; +0,096]), ni que la permutation. L’écart à CUT est −0,131 point (IC [−0,268 ; +0,006]). Rien ne justifie de préférer cette hiérarchie sur l’objectif directionnel.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/parentpath_h1.py), [agrégats](metrics.json). Deux répliques identiques ; tests de structure, égalités, échelle et mutation du futur. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/parentpath_h1.py exotic460/a`. Réserve fermée ; pas de sortie par origine.
