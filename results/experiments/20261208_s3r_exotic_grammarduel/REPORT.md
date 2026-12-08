# H1-463 · GRAMMARDUEL : deux modèles de transitions modifient peu les décisions

Deux grammaires probabilistes apprennent comment les lettres passées s’enchaînent selon la direction de l’heure suivante. On compare leur vraisemblance pour un même mot, puis on ajoute une correction fixe à CUT. Sur 43 800 origines, la version à transitions change 39 décisions, contre 8 avec les seules fréquences et 58 avec l’ordre permuté. Sur 43 056 fenêtres ajustables, aucune correction n’atteint la borne préenregistrée.

| Bras sur 43 800 origines | Direction H+1 équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Deux tables de transitions | 55,699 % | 0,245641 |
| Sans ordre | 55,719 % | 0,245642 |
| Ordre permuté | 55,677 % | 0,245641 |

L’écart à CUT est −0,016 point (IC apparié mensuel [−0,043 ; +0,010]) ; l’écart au témoin sans ordre est −0,020 point [−0,043 ; +0,003]. Rien ne justifie de préférer les transitions. Les correctifs minuscules ne prouvent pas que les mots sont intrinsèquement imprévisibles ; seul ce couplage de cinq lettres et d’un poids préenregistré est testé.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/grammarduel_h1.py), [agrégats](metrics.json). Deux répliques identiques ; histogrammes synthétiques identiques, ordre distinct, permutation déterministe, labels non TRAIN sans effet et garde éprouvée. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/grammarduel_h1.py exotic463/a`. Réserve fermée ; pas de sortie par origine.
