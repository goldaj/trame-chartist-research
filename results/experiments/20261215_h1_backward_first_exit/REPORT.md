# H+1 : découpe selon l’âge du dernier écart de prix

À chaque origine, en remontant sur 24 clôtures connues, le premier franchissement autour du dernier prix est déterminé de chaque côté, ou censuré. Fixture : deux permutations de mêmes niveaux et dernier prix différencient exactement l'âge de franchissement. Le test de troncature du flux passe. Le plus récent et le plus ancien diffèrent en représentation sur 8 734/8 759 et 8 756/8 759 fenêtres. Les deux côtés sont observés sur 3 405 puis 3 112 origines. Les frontières sont causales à l'origine, non disponibles rétroactivement à la date d'un franchissement.

| BA | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,825 % | 53,813 % |
| Commun | 56,761 % | 53,512 % |
| Âge du franchissement le plus récent, orienté | 56,692 % | 53,354 % |
| Même âge, sans orientation | 56,775 % | 53,456 % |
| Âge du franchissement le plus ancien | 56,542 % | 53,393 % |

Le candidat principal répare/dégrade 88/100 puis 88/128 décisions. Différence appariée avec CUT −0,134/−0,460 point et intervalles [−0,463 ; +0,155] puis [−0,786 ; −0,131]. Le candidat ne bat pas non plus le témoin non orienté. Représentation différente, pas d'amélioration de prévision. Cohortes historiques pré-2022 uniquement.

Rejouer `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-H1-visibilité/check.py>`. [Protocole](PROTOCOL.md), [métriques](metrics.json).