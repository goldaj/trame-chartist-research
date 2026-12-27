# Aire signée du chemin prix-volume J+1

[Protocole](PROTOCOL.md) gelé au commit 988f0d2eb94d7d413525d149d4b26cef597a01ee. 48 ajustements, 256 fixtures PASS (aire paire=aire incrémentale, inversion et concaténation). BA en %.

| Fenêtre | N | LAST | BAG | VOL | AREA | JOINT | PERM | PERM-JOINT | ENDPOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 365 | 44.059 | 55.986 | 50.092 | 49.737 | 50.242 | 47.949 | 49.211 | 47.549 |
| 2016–2016 | 366 | 53.068 | 55.110 | 50.797 | 52.582 | 51.310 | 53.223 | 50.137 | 49.130 |
| 2017–2017 | 365 | 46.597 | 47.288 | 49.563 | 47.671 | 45.631 | 52.602 | 50.206 | 52.712 |
| 2018–2018 | 365 | 55.632 | 47.965 | 45.217 | 50.514 | 46.998 | 49.950 | 51.326 | 48.495 |
| 2019–2019 | 365 | 51.005 | 53.794 | 50.658 | 48.165 | 47.102 | 49.678 | 51.322 | 46.933 |
| 2020–2021 | 731 | 57.362 | 50.398 | 55.983 | 54.046 | 53.822 | 55.416 | 54.380 | 50.124 |

2020/21 AREA54,046 vs LAST57,362, PERM55,416 ; JOINT53,822 vs PERM-JOINT54,380. 435/731 symboles AREA diffèrent de PERM, mais aucun gain d'ordre. 2015 AREA dépasse LAST faible avec borne positive mais pas PERM ; 2017 PERM bat plus nettement LAST, suggérant que cette structure n'isole pas de relation exploitable. Aucun transport. L'aire est antisymétrique, pas une identification économique de lead/lag. [Agrégats par classe](metrics.json), [code](run.js), source historique épinglée, aucun prix/cas/poids publié, réserve fermée, pas de promotion.
