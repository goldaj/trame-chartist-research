# D1-79 · SHADOW

Soustraire la part d'une trajectoire que reproduisent les deux jours précédents donne **53,27 % contre 54,52 %** pour TWIN (−1,25 point, IC mensuel apparié 95 % [−2,01 ; −0,48]) sur 1 826 jours ; aucun pli annuel gagnant face à TWIN.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN seul | 54,52 % | 0,247736 |
| TWIN + résidu de projection | 53,27 % | 0,247678 |
| TWIN + jours explicatifs tournés de 5h | 53,97 % | 0,247792 |
| TWIN + profil du jour sans retrait | 53,51 % | 0,247688 |

La soustraction change le signe de la somme des retours sur **132 jours (7,2 %)**, et celui des six dernières heures sur **142 (7,8 %)**. Les trois extensions ont un rang effectif centré de quatre. Le Brier ponctuel descend malgré une direction moins bonne ; pas d'intervalle de Brier ni promotion. Le fait de retirer un motif antérieur ne prouve pas qu'on a isolé une innovation de marché.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_79_SHADOW.md) · [Code](../../../research/s3r_d1/shadow.py) · [Agrégats](metrics.json). Fixtures colinéarité, orthogonalité, échelle et futur passées, TWIN et replay bit à bit. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.shadow --out daily79`. Réserves intactes.
