# J+1 — tiers des positions d'ouverture et clôture

**Piste non retenue.** [Protocole](PROTOCOL.md) et [code](run.js) figés dans e9b6e56980f4adcdfded8e90273fdc6e4f259772 avant calcul. [Agrégats](results.json) : 180 scores/rejeux, 144/144 BA parent identiques, 36 nouveaux. FNV-1a 64 du JSON `34f64db5d3646c0` (427 609 octets ASCII). Deux exécutions identiques, 19.852 s et 19.821 s, 116 préfixes inchangés, 6 561 nouvelles fixtures ternaires ; états réels et tournés diffèrent après quantification dans 3 240 / 3 142 / 3 240 cas. Les tiers d'O et C décrivent des extrémités, pas un trajet, une durée ni un ordre des extrema.

| Bras | 2019 BA % | 2020–21 BA % | borne Δ LAST récente pp | double support récent /731 |
|---|---:|---:|---:|---:|
| LAST | 48,995 | 57,362 | — | — |
| COUNT8 | 50,239 | 52,992 | — | — |
| THIRD-MOVE | 52,730 | 50,756 | -10,377 | 731 |
| THIRD-MOVE-ROT | 52,315 | 51,108 | -9,632 | 731 |
| THIRD-RESIDE | 45,970 | 54,344 | -5,166 | 681 |
| THIRD-RESIDE-ROT | 47,881 | 55,662 | -3,579 | 693 |
| THIRD-CROSS | 51,916 | 44,780 | -17,028 | 713 |
| THIRD-CROSS-ROT | 49,089 | 52,582 | -8,251 | 716 |

THIRD-RESIDE récent : 50 réparations/83 dégradations, classe 0 48R/2D contre classe 1 2R/81D, borne −5,166 pp LAST et −2,257 COUNT8. Malgré 593 codes différents de SIGNED, le plafond sous double support ne dépasse pas LAST. Rotation meilleure nominalement (55,662 %), pas de gain robuste. THIRD-CROSS récent fait 44,780 %, malgré support TRAIN 731/731 et double 713/731 ; 156R/238D, 46R/139D classe 0 et 110R/99D classe 1. Sa rotation 52,582 % bat le bras réel (borne +5,194 pp), mais est sous LAST ; l'appariement exact des extrémités n'apporte donc pas de gain transportable. 

Maximum des 36 scores, THIRD-MOVE-ROT 2015 : 57,901 %, borne +7,865 pp sur LAST mais −2,513 sur COUNT8, puis 51,108 % récent. Plafond maximal sous double support 58,584 % (THIRD-MOVE 2015, score réel52,550). Récent cap maximal 58,232 % sur rotation MOVE. 7/36 bornes positives LAST, aucune COUNT8, aucune les deux, aucune BA/plafond soutenu ≥60 %, aucun alias exact LAST. Aucun choix post-hoc ni promotion. Réserve 2022–26 fermée ; TWIN non reproduit ici, témoins appariés locaux. Aucun prix, poids ni décisions individuelles publiés.

Reproduction : `node run.js <CSV_2012_2021>` (préfixe vérifié du corpus au protocole, pas la réserve).
