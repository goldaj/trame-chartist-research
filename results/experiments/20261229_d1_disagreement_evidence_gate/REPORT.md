# Accumuler les désaccords avant de changer d'expert — J+1

29 décembre 2026 ; [protocole](PROTOCOL.md) gelé au commit e632f562bb1c6c4d8853b6926746db4419065772. Deux replays V8 identiques sur 3 632 origines source (FNV-1a vérifié), 10 fixtures seuil/accord/délai/retour, 144 altérations de labels DEV avec invariance des décisions jusque-là. 66 évaluations, 18 experts fixes / 6 témoins roulants / 42 routeurs ; aucune réserve.

BA et bornes en %, écarts en points de pourcentage. « Act. » nombre d'origines où le routeur choisit un expert autre que LAST, « Sw. » modifications du choix par rapport à la décision précédente (initialisé LAST au début de DEV, inclut première sortie différente). Les changements de décisions effectifs sont distincts et les [métriques](metrics.json) détaillent toutes les comparaisons.

## 2015–2015 — 365 DEV / 710 TRAIN / 365 calibration

| Bras | BA | Act. | Sw. | Flips vs LAST | R/D vs LAST | Borne LAST | Borne COUNT | Borne CLOSE | Borne ROLL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 0 | 0 | 0 | 0/0 | 0,000 | -17,382 | -7,303 | -14,804 |
| COUNT8 | 55,274 | 365 | 0 | 239 | 139/100 | 4,540 | 0,000 | 3,914 | 0,275 |
| CLOSELOCATION | 46,513 | 365 | 0 | 131 | 68/63 | -2,447 | -13,316 | 0,000 | -11,547 |
| ROLL90-PAIR | 53,031 | 339 | 10 | 223 | 127/96 | 2,630 | -4,767 | 1,775 | 0,000 |
| CUSUM3-COUNT | 55,274 | 365 | 1 | 239 | 139/100 | 4,540 | 0,000 | 3,914 | 0,275 |
| CUSUM10-COUNT | 55,274 | 365 | 1 | 239 | 139/100 | 4,540 | 0,000 | 3,914 | 0,275 |
| CUSUM3-CLOSE | 41,778 | 250 | 6 | 89 | 39/50 | -6,301 | -18,488 | -7,710 | -16,165 |
| CUSUM10-CLOSE | 42,196 | 106 | 2 | 40 | 16/24 | -4,965 | -18,874 | -8,536 | -16,498 |
| CUSUM3-BOTH | 55,274 | 365 | 1 | 239 | 139/100 | 4,540 | 0,000 | 3,914 | 0,275 |
| CUSUM10-BOTH | 55,274 | 365 | 1 | 239 | 139/100 | 4,540 | 0,000 | 3,914 | 0,275 |
| CUSUM10-BOTH-D1 | 55,274 | 365 | 1 | 239 | 139/100 | 4,540 | 0,000 | 3,914 | 0,275 |

## 2016–2016 — 366 DEV / 1075 TRAIN / 365 calibration

| Bras | BA | Act. | Sw. | Flips vs LAST | R/D vs LAST | Borne LAST | Borne COUNT | Borne CLOSE | Borne ROLL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 46,932 | 0 | 0 | 0 | 0/0 | 0,000 | -13,006 | -4,139 | -11,544 |
| COUNT8 | 54,954 | 366 | 0 | 212 | 118/94 | 2,702 | 0,000 | 0,489 | -0,820 |
| CLOSELOCATION | 47,299 | 366 | 0 | 72 | 34/38 | -3,210 | -14,109 | 0,000 | -11,673 |
| ROLL90-PAIR | 53,205 | 325 | 19 | 175 | 96/79 | 0,704 | -4,302 | -0,649 | 0,000 |
| CUSUM3-COUNT | 54,954 | 366 | 1 | 212 | 118/94 | 2,702 | 0,000 | 0,489 | -0,820 |
| CUSUM10-COUNT | 54,954 | 366 | 1 | 212 | 118/94 | 2,702 | 0,000 | 0,489 | -0,820 |
| CUSUM3-CLOSE | 47,500 | 99 | 1 | 19 | 10/9 | -0,740 | -12,806 | -3,277 | -11,031 |
| CUSUM10-CLOSE | 46,932 | 0 | 0 | 0 | 0/0 | 0,000 | -13,006 | -4,139 | -11,544 |
| CUSUM3-BOTH | 54,954 | 366 | 1 | 212 | 118/94 | 2,702 | 0,000 | 0,489 | -0,820 |
| CUSUM10-BOTH | 54,954 | 366 | 1 | 212 | 118/94 | 2,702 | 0,000 | 0,489 | -0,820 |
| CUSUM10-BOTH-D1 | 54,954 | 366 | 1 | 212 | 118/94 | 2,702 | 0,000 | 0,489 | -0,820 |

## 2017–2017 — 365 DEV / 1440 TRAIN / 366 calibration

| Bras | BA | Act. | Sw. | Flips vs LAST | R/D vs LAST | Borne LAST | Borne COUNT | Borne CLOSE | Borne ROLL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 46,597 | 0 | 0 | 0 | 0/0 | 0,000 | -7,243 | -7,254 | -6,834 |
| COUNT8 | 49,180 | 365 | 0 | 151 | 86/65 | -3,029 | 0,000 | -6,091 | -5,244 |
| CLOSELOCATION | 49,659 | 365 | 0 | 182 | 110/72 | -0,955 | -4,802 | 0,000 | -3,014 |
| ROLL90-PAIR | 49,197 | 359 | 24 | 165 | 97/68 | -2,218 | -5,050 | -4,056 | 0,000 |
| CUSUM3-COUNT | 48,104 | 267 | 3 | 112 | 63/49 | -2,880 | -3,416 | -6,183 | -5,110 |
| CUSUM10-COUNT | 48,133 | 203 | 1 | 81 | 45/36 | -1,966 | -4,788 | -5,658 | -4,874 |
| CUSUM3-CLOSE | 49,659 | 365 | 1 | 182 | 110/72 | -0,955 | -4,802 | 0,000 | -3,014 |
| CUSUM10-CLOSE | 48,199 | 313 | 1 | 149 | 88/61 | -1,616 | -5,889 | -3,965 | -5,118 |
| CUSUM3-BOTH | 49,659 | 365 | 1 | 182 | 110/72 | -0,955 | -4,802 | 0,000 | -3,014 |
| CUSUM10-BOTH | 48,199 | 313 | 1 | 149 | 88/61 | -1,616 | -5,889 | -3,965 | -5,118 |
| CUSUM10-BOTH-D1 | 47,968 | 312 | 1 | 148 | 87/61 | -1,998 | -6,166 | -4,487 | -5,365 |

## 2018–2018 — 365 DEV / 1806 TRAIN / 365 calibration

| Bras | BA | Act. | Sw. | Flips vs LAST | R/D vs LAST | Borne LAST | Borne COUNT | Borne CLOSE | Borne ROLL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 55,632 | 0 | 0 | 0 | 0/0 | 0,000 | 0,961 | -0,341 | 0,802 |
| COUNT8 | 51,347 | 365 | 0 | 95 | 40/55 | -7,594 | 0,000 | -6,587 | -5,629 |
| CLOSELOCATION | 54,246 | 365 | 0 | 19 | 7/12 | -3,062 | -1,071 | 0,000 | -1,247 |
| ROLL90-PAIR | 53,386 | 131 | 16 | 28 | 10/18 | -3,858 | -1,936 | -3,279 | 0,000 |
| CUSUM3-COUNT | 53,128 | 176 | 2 | 41 | 16/25 | -4,703 | -0,748 | -3,642 | -2,919 |
| CUSUM10-COUNT | 53,128 | 176 | 2 | 41 | 16/25 | -4,703 | -0,748 | -3,642 | -2,919 |
| CUSUM3-CLOSE | 55,632 | 0 | 0 | 0 | 0/0 | 0,000 | 0,961 | -0,341 | 0,802 |
| CUSUM10-CLOSE | 55,632 | 0 | 0 | 0 | 0/0 | 0,000 | 0,961 | -0,341 | 0,802 |
| CUSUM3-BOTH | 53,128 | 176 | 2 | 41 | 16/25 | -4,703 | -0,748 | -3,642 | -2,919 |
| CUSUM10-BOTH | 53,128 | 176 | 2 | 41 | 16/25 | -4,703 | -0,748 | -3,642 | -2,919 |
| CUSUM10-BOTH-D1 | 53,128 | 177 | 2 | 41 | 16/25 | -4,703 | -0,748 | -3,642 | -2,919 |

## 2019–2019 — 365 DEV / 2171 TRAIN / 365 calibration

| Bras | BA | Act. | Sw. | Flips vs LAST | R/D vs LAST | Borne LAST | Borne COUNT | Borne CLOSE | Borne ROLL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 48,995 | 0 | 0 | 0 | 0/0 | 0,000 | -7,324 | -7,866 | -9,017 |
| COUNT8 | 50,239 | 365 | 0 | 229 | 116/113 | -5,216 | 0,000 | -4,577 | -7,072 |
| CLOSELOCATION | 50,595 | 365 | 0 | 231 | 120/111 | -3,986 | -3,313 | 0,000 | -6,115 |
| ROLL90-PAIR | 53,566 | 278 | 32 | 167 | 92/75 | -0,415 | -0,413 | -1,138 | 0,000 |
| CUSUM3-COUNT | 50,356 | 237 | 3 | 152 | 78/74 | -4,225 | -3,340 | -4,061 | -6,938 |
| CUSUM10-COUNT | 48,329 | 149 | 2 | 91 | 44/47 | -5,219 | -6,391 | -6,870 | -9,111 |
| CUSUM3-CLOSE | 48,832 | 312 | 4 | 192 | 97/95 | -5,977 | -6,637 | -5,286 | -9,134 |
| CUSUM10-CLOSE | 49,730 | 293 | 2 | 177 | 91/86 | -4,295 | -5,453 | -4,030 | -7,749 |
| CUSUM3-BOTH | 51,790 | 365 | 4 | 228 | 120/108 | -3,214 | -2,326 | -0,739 | -5,000 |
| CUSUM10-BOTH | 49,497 | 293 | 4 | 178 | 91/87 | -4,495 | -5,713 | -4,198 | -8,192 |
| CUSUM10-BOTH-D1 | 49,497 | 293 | 4 | 180 | 92/88 | -4,560 | -5,648 | -4,041 | -8,045 |

## 2020–2021 — 731 DEV / 2536 TRAIN / 365 calibration

| Bras | BA | Act. | Sw. | Flips vs LAST | R/D vs LAST | Borne LAST | Borne COUNT | Borne CLOSE | Borne ROLL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57,362 | 0 | 0 | 0 | 0/0 | 0,000 | 1,056 | -1,044 | -0,587 |
| COUNT8 | 52,992 | 731 | 0 | 232 | 99/133 | -7,871 | 0,000 | -7,896 | -6,368 |
| CLOSELOCATION | 57,132 | 731 | 0 | 37 | 17/20 | -1,507 | 0,584 | 0,000 | -1,059 |
| ROLL90-PAIR | 56,311 | 366 | 22 | 63 | 28/35 | -2,625 | 0,320 | -2,731 | 0,000 |
| CUSUM3-COUNT | 55,686 | 136 | 6 | 53 | 21/32 | -3,042 | -0,606 | -3,144 | -2,267 |
| CUSUM10-COUNT | 57,362 | 0 | 0 | 0 | 0/0 | 0,000 | 1,056 | -1,044 | -0,587 |
| CUSUM3-CLOSE | 56,982 | 708 | 2 | 36 | 16/20 | -1,759 | 0,452 | -0,442 | -1,262 |
| CUSUM10-CLOSE | 57,362 | 0 | 0 | 0 | 0/0 | 0,000 | 1,056 | -1,044 | -0,587 |
| CUSUM3-BOTH | 56,510 | 708 | 6 | 56 | 25/31 | -2,432 | 0,139 | -1,503 | -1,496 |
| CUSUM10-BOTH | 57,362 | 0 | 0 | 0 | 0/0 | 0,000 | 1,056 | -1,044 | -0,587 |
| CUSUM10-BOTH-D1 | 57,362 | 0 | 0 | 0 | 0/0 | 0,000 | 1,056 | -1,044 | -0,587 |

## Conclusion

- 2015–16, CUSUM-BOTH choisit COUNT8 sur l'intégralité des fenêtres ; ce ne sont pas des gains de sélection au-delà de COUNT8. 2017, CUSUM3-BOTH exact CLOSELOCATION ; CUSUM10-BOTH 48,199 % vs LAST 46,597 %, sans borne positive. En 2019, ROLL90 53,566 % vs LAST 48,995 % (borne −0,415), supérieur à tous les CUSUM ; aucun gain robuste contre les experts.
- 2020–21 : **les quatre bras à seuil 10 (COUNT, CLOSE, BOTH, BOTH-D1) ne choisissent jamais de challenger**, exactement LAST 57,362 %. Le seuil 3 sur CLOSE active 708 jours, mais ne change que 36 décisions (16R/20D) ; BA 56,982 %, borne −1,759 contre LAST. BOTH3 aussi actif sur 708, seulement 56 changements (25R/31D), BA 56,510 %. Cette dissociation activation/flip est centrale. COUNT3 active 136 jours avec 21R/32D et BA55,686 %. ROLL90-PAIR 56,311 % avec 63 changements et 22 bascules de choix, reste sous LAST.
- Aucun bras n'a des bornes positives contre LAST, COUNT8, CLOSELOCATION et ROLL sur fenêtre récente et ancienne ; le score de preuve réduit les changements (seuil 10) mais n'ajoute pas de capacité de détection. Les gains sont exploratoires non corrigés ; **pas d'interprétation comme test séquentiel valide**, l'hypothèse de Bernoulli indépendante n'a pas été établie, réinitialisations répétées. Ne pas retuner. Réserve fermée, TWIN 56,317 % non apparié, objectif 60 % non confirmé.

Reproduction `node run.js <CSV strict Bitstamp 2012–21>`, deux exécutions identiques, moteur V8, aucune sortie par cas, prix ni poids publiés.
