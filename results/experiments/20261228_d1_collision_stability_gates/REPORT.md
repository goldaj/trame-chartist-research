# Portes de stabilité J+1 : elles réduisent les dégâts mais ne battent pas LAST

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 50 évaluations, 12/12 parités FULL avec le pilote légal. TRAIN 2 537 avant 2019 et 2 902 avant 2020, quatre blocs chronologiques. Aucune cellule choisie avec la réponse DEV ; SUPPORT exige cinq cas par classe dans chaque bloc, ABS exige orientation absolue stable, REL opposition stable à LAST local. Repli strict sur LAST hors cellule.

| Bras (2020/21) | FULL | SUPPORT | ABS | REL |
|---|---:|---:|---:|---:|
| DIRECTED | 53,731 % | 54,859 % | 57,362 % | 57,362 % |
| UNDIRECTED | 51,205 % | 51,417 % | 57,362 % | 57,307 % |
| VERTEX | 49,582 % | 49,582 % | 57,362 % | 57,362 % |
| FIX4 | 52,162 % | 52,162 % | 56,556 % | 57,362 % |
| CLOCK-LAG | 52,971 % | 53,826 % | 56,850 % | 57,362 % |
| TOKEN-LAG | 50,976 % | 51,405 % | 56,850 % | 56,210 % |

LAST 2020/21 57,362 %. Les trois portes absolues actives (FIX4 77 dates, CLOCK-LAG 53, TOKEN-LAG 53) ont chacune une bonne réponse brute nette supplémentaire, mais détériorent la BA (56,556/56,850/56,850 %), bornes négatives −2,514/−2,173/−2,173 pp. Il s'agit de cellules éventuellement communes, pas trois gains indépendants. REL UNDIRECTED s'active 18 fois et perd deux réponses nettes ; REL TOKEN-LAG 86 fois, −16 net. Les autres portes reviennent exactement à LAST. Les filtres améliorent certains bras FULL/SUPPORT perdants, sans gain au-dessus du simple témoin.

En 2019, DIRECTED-SUPPORT 56,787 % vs LAST51,005 % (+20 net, borne −0,396 pp), puis 54,859 % vs57,362 % (−25 net) ; ABS aucun déclenchement dans ce premier DEV et REL seulement deux bras. Les seuils de soutien et de stabilité ne suffisent donc pas à sélectionner des corrections utiles à travers les époques. Pas de retune, aucune promotion, aucune réserve. Résultats agrégés seuls.
