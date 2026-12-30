# GRAM J1 — Concordance ordinale prix-volume : aucune robustesse

[Protocole préalable](PROTOCOL.md) · [Code](run.js) · [Agrégats](results.json) · gel e81d9d86694f902a4c99bb58ef8af4e5d7267266.

**72 scores sur six fenêtres historiques, 18 rejeux de témoins et 54 scores nouveaux (dont contrôles) ; aucune promotion.** Les 12/12 BA LAST/COUNT8 du parent triplets ordinaux et les six BA RANGE-SIGNED du parent J1 sont reproduites précisément. Donnée D1 Bitstamp BTC/USD strictement 2012–2021, FNV64 d'entrée vérifié ; 6 561 mots synthétiques, 6 454 distinctions de classe face à la rotation et 6 304 face à la valeur absolue dans la fixture où volume suit le rendement. Fixture d'invariance affine et inversion simultanée, 116 contrôles de préfixes. Deux exécutions identiques V8 (6,752 et 7,605 s, seconde durée incluant récupération du parent ; FNV64 JSON 31d85d927fab154e). Hors réserve.

## Précision équilibrée (%)

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 46,932 | 53,403 | 55,632 | 48,995 | 57,362 |
| COUNT8 | 55,274 | 54,954 | 49,180 | 51,347 | 50,239 | 52,992 |
| VOL-SIGNED | 48,845 | 45,476 | 49,606 | 53,792 | 53,214 | 53,826 |
| VOL-ABS | 51,107 | 46,071 | 46,832 | 55,741 | 50,837 | 55,894 |
| VOL-SIGN | 55,079 | 44,469 | 49,897 | 48,381 | 51,103 | 54,806 |
| VOL-TIME | 47,947 | 49,588 | 51,144 | 52,347 | 50,990 | 53,424 |
| VOL-ROT | 45,103 | 45,256 | 45,463 | 52,521 | 51,154 | 52,545 |
| VOL-LAG7 | 45,503 | 48,214 | 50,806 | 53,655 | 53,599 | 47,713 |
| VOL-REV | 48,162 | 47,372 | 49,777 | 55,073 | 50,853 | 51,856 |
| RANGE-SIGNED | 50,741 | 48,013 | 48,026 | 49,703 | 54,460 | 49,912 |
| VOL-CHANGE | 51,569 | 50,229 | 53,861 | 51,358 | 49,160 | 52,049 |
| VOL-CHANGE-ABS | 44,059 | 49,881 | 54,474 | 51,410 | 54,879 | 54,715 |

**Lecture appariée récente, 731 mêmes jours.** VOL-SIGNED 53,826 % contre LAST 57,362 %, 80 réparations et 106 dégradations (classe0 : 36/47 ; classe1 :44/59), borne descriptive unilatérale −5,982 pp face à LAST et −2,278 face à ROT. Appui double 731/731. Le volume fournit de nombreux codes différents de l'étendue (399/731), mais cela ne démontre ni nouvelle information exploitable ni transfert du signe. VOL-ABS, meilleur des nouveaux bras (55,894 %), répare 91 cas, en dégrade 90, avec un déséquilibre de classe (13/78 et 78/12) ; borne −4,361 pp contre LAST. Deux bras affichent une borne positive contre COUNT8 seulement en 2018 (ABS et REV), mais sous zéro face à LAST. Le maximum de BA récente du groupe reste inférieur à LAST.

**Capacité rétrospective.** Seul VOL-SIGNED 2015 a un plafond double ≥60 %, 60,659 % sur 365/365 jours, mais sa prévision causale atteint seulement 48,845 % et la borne absolue 44,857 %. Gain local descriptif vs LAST (borne +0,751 pp) mais négatif face à COUNT8 (−11,814) et ROT (−0,629). En 2020–21 plafond 57,398 %, presque égal à LAST. Parmi 54 nouveaux scores, 4 bornes positives LAST, 2 COUNT8, aucune les deux, aucune BA ≥60 %. Une seule décision de bras complète est exactement alias LAST (VOL-CHANGE-ABS en 2015). Il est impossible de transférer une correspondance rétrospective cellule→classe sans apprendre à reconnaître les bonnes décisions à l'origine.

Ce n'est pas une comparaison appariée à CUT/TWIN : leurs vecteurs exacts ne font pas partie de cette expérience. Ne pas attribuer une direction au volume, ni interpréter une bougie agrégée comme du flux initiateur. Le contrôle rang/étendue, le volume tourné et retardé ont le même apprentissage et les mêmes cibles ; leur support peut différer. Aucun nouveau seuil ou modèle sélectionné, aucun conseil de placement ni estimation de rentabilité. **Pas de transport et pas de confirmation à 60 %.** Prochain volet : famille distincte, pas de réajustement sur ces dates.
