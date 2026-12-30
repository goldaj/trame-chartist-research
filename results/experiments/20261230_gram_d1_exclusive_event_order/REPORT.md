# Grammaire J+1 — ordre des événements exclusifs

**Résultat : non retenu.** [Protocole](PROTOCOL.md) et [code](run.js) figés dans b1b5bbc71a9fdfdf4c3e198ef34fe21d15ebf296 avant calcul. [Agrégats](results.json) : 216 scores/rejeux, 180/180 BA parent identiques, 36 nouveaux ; deux reprises 23.009 s et 21.974 s identiques, FNV64 `f9cb94eb94156f42` (526 793 octets). 6 561 nouvelles fixtures dont 3 821 / 3 876 / 3 873 codes différant de la rotation et 116 préfixes inchangés. Le flux exclusif ne suppose aucun ordre intrajournalier : 0 indique accord des deux rangs, pas absence de marché.

| Bras | 2019 BA % | 2020–21 BA % | borne Δ LAST récente pp | double support récent /731 |
|---|---:|---:|---:|---:|
| LAST | 48,995 | 57,362 | — | — |
| COUNT8 | 50,239 | 52,992 | — | — |
| EXCL-PAIR | 46,320 | 50,780 | -10,091 | 688 |
| EXCL-PAIR-ROT | 47,384 | 45,856 | -16,905 | 695 |
| EXCL-GAP | 44,191 | 51,800 | -9,408 | 703 |
| EXCL-GAP-ROT | 47,330 | 47,357 | -14,514 | 694 |
| EXCL-MAX | 50,640 | 50,409 | -11,266 | 706 |
| EXCL-MAX-ROT | 49,378 | 49,174 | -12,530 | 695 |

**Contrôle d'ordre.** PAIR et GAP récents font mieux que leur rotation, bornes +0,395 et +0,973 pp respectivement ; néanmoins 50,780 et 51,800 % sous LAST 57,362 %. GAP 170R/209D (classe0 74R101D, classe1 96R108D), borne −9,408 LAST et −4,969 COUNT8. Dans 2019 toutes les bornes vs rotation des bras réels sont négatives. Cela distingue l'ordre mais pas un décodeur prédictif.

Plus haut résultat EXCL-PAIR 2018 59,437 % (64R50D, absolue basse 55,673 %, b −0,053 LAST, +3,917 COUNT8, +5,264 rotation, double support 352/365). L'effet ne se transporte pas : 46,320 % en 2019, 50,780 % récent. Plafond maximal sous double support 59,487 % EXCL-PAIR 2016, réel 53,645 %, cap récent 58,526 % GAP. 6/36 bornes positives LAST, 1 COUNT8, aucune les deux, aucune BA/plafond soutenu ≥60 %, aucun alias exact LAST.

Aucune promotion ; réserve 2022–26 fermée. Comparateurs appariés locaux, TWIN gelé non reproduit ici. Aucun prix, poids ou résultat individuel diffusé. Reproduction `node run.js <CSV_2012_2021>` (préfixe vérifié uniquement).
