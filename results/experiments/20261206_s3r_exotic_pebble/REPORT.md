# H1-89 · PEBBLE

**55,504 % avec quatre niveaux quantiles, contre 55,714 % pour CUT continu**. Le critère de non-infériorité n'est pas satisfait. Même 43 800 origines, cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT continu | 55,714 % | 0,245642 |
| PEBBLE, 4 niveaux quantiles | 55,504 % | 0,246008 |
| 4 niveaux à intervalles uniformes | 55,312 % | 0,245939 |
| 16 niveaux quantiles | 55,549 % | 0,245932 |
| 2 niveaux | 55,115 % | 0,246194 |

PEBBLE – CUT : −0,210 point, IC mensuel apparié 95 % −0,395 à −0,015 point. L'écart reste dans la marge −0,20 point sur seulement 2/5 années, et sa borne basse la dépasse en valeur absolue. PEBBLE – uniforme : +0,193 point, IC +0,001 à +0,370, mais seulement 3/5 années gagnantes. Les 16 niveaux réduisent le coût directionnel face à quatre niveaux sans l’annuler. Sur 2021, 16 colonnes sont discrétisées ; à quatre niveaux, une n'occupe que trois niveaux, les 15 autres en occupent quatre.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_89_PEBBLE.md) : `be19abeaf7edd0f0f57ced749a7c456f9b02cd5d`. Tests synthétiques : ex æquo, colonnes intactes, monotonicité, cardinalité et ajustement TRAIN seulement. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.pebble --manifest input-manifest.json --out exotic89`. Aucun prix ou cas unitaire publié.

**Suite** : audit des prévisions archivées depuis LEDGER (61–89), en distinguant scores, témoins, alias de directions et résultat simultané contre CUT. Pas d'ajustement à partir des cibles réservées.
