# H+1 · Or et dix ans réel : la décomposition reste sous CUT

Les **502 séances** nominales et réelles 2020/21 concordent par date dans les [XML du Trésor](https://home.treasury.gov/treasury-daily-interest-rate-xml-feed). Sur **8 760 cibles 2021**, CUT fait **53,807 %** ; PAXG seul avec horloge **53,317 %**.

| Taux à dix ans | Ajout au bloc PAXG | Produit avec PAXG |
|---|---:|---:|
| Réel TIPS | 53,209 % | 53,251 % |
| Nominal | 53,338 % | 53,231 % |
| Compensation nominal − réel | 53,222 % | 53,453 % |

Le produit réel retardé fait **53,152 %**. L’interaction compensation est le meilleur bras de ce lot, mais reste **−0,354 point** sous CUT (IC apparié [−0,693 ; +0,062] point) ; **195 réparations et 226 nouvelles erreurs**. Ne pas confondre cette compensation avec une anticipation pure ni avec une source indépendante du nominal et du réel.

Mêmes 2 889 heures TRAIN et 8 678 MONITOR admissibles, CUT sur les autres, cinq bougies PAXG non conformes écartées. Admission des taux lendemain 06 UTC simulée, aucune révision future jointe ; garde de changement méthodologique. Le résultat ne généralise pas à toutes les horloges ni à l’or spot. Empreintes des fichiers 2020/21 dans le [code](replay.py), [protocole](PROTOCOL.md), [mesures](metrics.json). Réserve fermée ; aucun résultat individuel publié.
