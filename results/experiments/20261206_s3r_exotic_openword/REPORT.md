# H1-93 · OPENWORD

**55,614 % contre 55,714 % pour CUT**. La composition de la pile encore ouverte n'améliore pas le sens de la prochaine clôture. Le témoin frugal s'approche de CUT sans le dépasser. Même 43 800 origines, cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT | 55,714 % | 0,245642 |
| CUT + net ordinal | 55,689 % | 0,245644 |
| OPENWORD | 55,614 % | 0,245613 |
| File | 55,641 % | 0,245628 |
| Brut, sans annulation | 55,554 % | 0,245592 |
| Frugal, âge signé | 55,710 % | 0,245637 |

OPENWORD – CUT : −0,100 point, IC mensuel apparié 95 % −0,185 à −0,011 point (1/5 années). OPENWORD – net : −0,075 point (−0,163 à +0,013; 1/5). OPENWORD – sans annulation : +0,061 point (−0,022 à +0,146; 4/5). Le Brier légèrement meilleur que CUT est descriptif; il ne constitue pas un gain directionnel.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_93_OPENWORD.md) : `b7b2494295925e0b98d04e42d2c45510f3929ad9`. Tests synthétiques : net conservé pour chaque mot, âge et signe vérifiés, pile vide, échelle et futur invariants, lacune neutralisée. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.openword --manifest input-manifest.json --out exotic93`. Aucun prix ou cas unitaire publié.

**Suite** : ne pas enrichir la pile à nouveau. Tester une forme qui dissocie probabilité de rester plat et direction conditionnelle à un déplacement, puis recompose exactement la hausse stricte à évaluer, sans abandonner les cas plats.
