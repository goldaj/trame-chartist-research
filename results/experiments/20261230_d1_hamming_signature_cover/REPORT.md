# J+1 · Quantifier les votes par couverture de Hamming

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Préenregistrement 3988638b890d332a7dd2636743d80f3f10c8ebd5. Parent 312/312 BA, 54 nouveaux bras-fenêtres, 366 évaluations/rejeux. Choix des prototypes sans labels, parmi les signatures TRAIN (premier état fréquent, puis plus éloigné du sous-ensemble déjà choisi). Repli à LAST si support CAL inférieur à cinq observations de chacune des classes. Aucun choix de K après MONITOR. 

| MONITOR | LAST (%) | HAM4 score / oracle libre / restreint (support) | HAM8 idem | HAM16 idem |
|---|---:|---|---|---|
| 2015 | 44.059 | 52.604 / 56.323 / 56.257 (357) | 53.085 / 58.067 / 58.067 (364) | 49.898 / 60.828 / 59.747 (320) |
| 2016 | 46.932 | 53.233 / 54.368 / 54.130 (362) | 52.381 / 54.771 / 53.727 (356) | 48.645 / 60.137 / 55.549 (314) |
| 2017 | 53.403 | 45.996 / 54.940 / 54.602 (363) | 47.104 / 56.090 / 55.768 (348) | 46.290 / 56.875 / 54.387 (303) |
| 2018 | 55.632 | 50.089 / 56.043 / 56.043 (365) | 48.363 / 56.222 / 56.211 (352) | 46.214 / 58.009 / 56.560 (324) |
| 2019 | 48.995 | 51.271 / 52.132 / 52.132 (360) | 53.782 / 54.981 / 53.835 (346) | 52.733 / 56.990 / 54.348 (332) |
| 2020–21 | 57.362 | 54.178 / 57.564 / 57.362 (725) | 53.369 / 57.362 / 57.362 (703) | 57.867 / 59.028 / 57.867 (635) |

**Résultat important 2020–21.** HAM16 57,867 %, gain nominal +0,505 point sur LAST 57,362 %, borne −1,544 point, absolue 55,232 %. 59 réparations et 46 dommages, toutes les 105 bascules orientées 0→1. Meilleur que COUNT (borne +1,650), retard (49,392 %, borne +4,407), shift (48,329 %, borne +5,936). 635/731 origines supportées, une cellule inédite en CAL, 728/731 dans des cellules mixtes, distance moyenne 4,278 bits, 634 codes distincts du retard. **Mais la BA atteinte est exactement le plafond oracle restreint à la même famille de cellules supportées !** Même en connaissant les réponses, et en autorisant une décision fixe pour toutes les cellules (y compris les cellules insuffisamment supportées), ce partitionnement ne peut dépasser 59,028 %. Le problème est donc maintenant la capacité de la représentation, pas seulement la qualité du routeur. Ni une augmentation de K sélectionnée par le score récent, ni un ajustement sur MONITOR ne constituent un test valide.

HAM4 : 54,178 %, borne −6,310 LAST, plafond libre 57,564 et restreint 57,362. HAM8 : 53,369 %, borne −6,638 LAST, même plafond libre et restreint de 57,362. 2019 HAM16 : 52,733 %, borne −2,187 LAST, plafond libre 56,990, restreint 54,348. 2015/16 K16 libre 60,828/60,137 mais support limité 59,747/55,549. La compression ne trouve pas ici de partition répétable et suffisamment discriminante. Témoin retard HAM8 en 2018 plafond libre/restreint 61,319, mais score 53,080 et borne −10,326 LAST ; ne pas optimiser le plafond seul.

7/54 bornes positives LAST, 0/54 positives simultanément LAST+COUNT, 0/54 scores nominaux ≥60 %. Aucun résultat promu. Contrôles : 72 fixtures distinctes (64 paires de mots trois bits, huit couvertures), 756 contrôles de préfixe, 116 préfixes des caractéristiques parent ; deux replays identiques 17.112 / 17.580 s. FNV 8bc16902c74ab2e0, réserve 2022–26 fermée. Choisir à l'avenir une représentation dont la capacité/soutien se vérifie sur TRAIN/CAL avant confrontation MONITOR, ou introduire une information nouvelle. Le plafond calculé n'interdit pas la généralisation structurée entre cellules, il est spécifique à chaque table fixe testée.
