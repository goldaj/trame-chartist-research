# D1 · Le contraste gros/petits volumes perd à l’échelle de la veille également

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Rang H+1](../20261215_h1_volume_rank_displacement/REPORT.md). Dix corps H2 sur les mêmes jours ; 1 093 fenêtres TRAIN. Les deux gros volumes et les deux petits portent des signes de somme opposés **172/366** et **159/364** fois. Aucune égalité aux frontières fortes/faibles.

| BA par année d’origine | 2020, 366 jours | 2021, 364 jours |
|---|---:|---:|
| TWIN local | **56,696 %** | **55,838 %** |
| Rang de volume observé | 55,810 % | 53,347 % |
| Rang de volume décalé dans la fenêtre | 56,696 % | 55,570 % |
| Rang par amplitude | 49,703 % | 52,540 % |
| Signe de la somme des corps | 53,391 % | 54,250 % |

Le token de volume réel corrige 4 jours dans chaque année, mais dégrade 7 puis 13 jours et le Brier empire. Le témoin décalé est presque toujours inactif (**0 puis 1** changement) : son meilleur score ne constitue pas un signal, il évite surtout des dommages. Sur 233 puis 232 fenêtres, il émet néanmoins un symbole différent du réel. Comme à H+1, la structure diffère sans que la prise en compte du rang améliore la direction.

Garde UTC avant fit, empreintes et absence de réserve contrôlées. Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`. Aucun prix ou cas publié.
