# H1-456 · INTERLACE : lire une heure sur deux modifie les clauses, pas la qualité de direction

Sur 43 056 fenêtres ajustables, les fils intercalés ont des signes opposés dans 54,89 % des clauses, contre 54,32 % pour les paires contiguës et 51,91 % pour le témoin permuté. Des proportions proches ne veulent pas dire les mêmes symboles : le couple terminal de signes diffère de la coupe contiguë dans 54,70 % des fenêtres.

| Bras sur 43 800 origines | Direction H+1 équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| INTERLACE | 55,572 % | 0,245566 |
| Paires contiguës | 55,599 % | 0,245558 |
| Ordre permuté | 55,606 % | 0,245558 |
| Marges simples | 55,579 % | 0,245567 |

INTERLACE modifie 1 050 décisions contre CUT et perd 0,142 point (IC apparié mensuel [−0,293 ; +0,006]). Rien n’isole un bénéfice des deux lectures décalées : le Brier comme la direction sont moins bons qu’avec les paires contiguës ou l’ordre permuté.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/interlace_h1.py), [agrégats](metrics.json). Deux répliques identiques ; ordre, échelle, dernier quadruplet ouvert et futur modifié vérifiés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/interlace_h1.py exotic456/a`. Réserve fermée, sorties individuelles privées.
