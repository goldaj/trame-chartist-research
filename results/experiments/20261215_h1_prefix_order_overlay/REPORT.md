# BTC H+1 : le préfixe filtré décrit mieux, mais ne prévoit pas mieux que CUT

Sur les mêmes 8 760 puis 8 759 origines, comparer l’ordre du chemin cumulé open–close sans gaps au pas 10/12, filtré par la borne p95 2019, ou final à 12/12. OHLC et CUT reproduits. Pour le dernier slot, le filtre ne donne un signe que sur 1 540 puis 2 893 heures, avec 11 puis 24 signes finaux mal décrits ; le préfixe sans filtre décrit mal 675 puis 684 heures. Les scores ci-dessous prévoient une **autre** heure, sans prétendre exécuter avant la fin des bougies.

| Bras | 2020 BA | 2021 BA |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Préfixe non filtré | 56,485 % | 53,326 % |
| Préfixe filtré | 56,565 % | 53,403 % |
| Ordre final | 56,532 % | 53,256 % |

Le filtre améliore légèrement les deux bras d’ordre, mais fait 77 réparations pour 100 dégâts puis 92 pour 128 face à CUT ; IC95 [−0,529 ; +0,030] puis [−0,802 ; −0,023] point. Pas de promotion, réserve fermée.
