# J+1 · Migration de la clôture précédente dans la fourchette courante

[Protocole préalable](PROTOCOL.md) · [Code](run.js) · [Agrégats complets](metrics.json), commit préalable `fbba8a6197b58448db5978a9b2d38b82d06340e7`. 48 évaluations sur six fenêtres : 36 grammaires/rotations nouvelles +12 témoins exacts du [parent](../20261231_d1_close_extrema_clock/REPORT.md), sans rejouer les autres modèles parents. Deux exécutions identiques (2,623 et 2,497 s), FNV64 JSON compact `2f56f7b77b329110`, 135 fixtures géométriques, 6 561 mots ternaires et 116 contrôles de préfixes. Les distances de codes sous rotation apparaissent respectivement sur 3924,3990,3040 fixtures. Aucune réserve ni optimisation après score.

| Fenêtre | N | Bras | BA % | Borne absolue % | Borne Δ LAST pp | Borne Δ COUNT pp | Borne Δ rotation pp | R/D vs LAST | Double support | Cap double % |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | ORIGIN-CLOSE | 53,364 | 48,638 | 4,718 | -8,116 | -6,290 | 93/60 | 339 | 58,401 |
| 2015 | 365 | ORIGIN-CLOSE-ROT | 53,214 | 48,429 | 1,450 | -6,109 | -6,495 | 126/94 | 343 | 57,190 |
| 2015 | 365 | ORIGIN-OPEN | 46,102 | 41,899 | 0,639 | -15,106 | -4,374 | 11/4 | 348 | 54,795 |
| 2015 | 365 | ORIGIN-OPEN-ROT | 46,821 | 43,482 | -0,768 | -13,400 | -3,196 | 38/26 | 365 | 55,941 |
| 2015 | 365 | ORIGIN-CONFLICT | 44,059 | 39,983 | 0,000 | -17,382 | -10,484 | 0/0 | 365 | 55,941 |
| 2015 | 365 | ORIGIN-CONFLICT-ROT | 50,470 | 46,323 | 2,467 | -10,461 | 2,467 | 79/58 | 365 | 57,439 |
| 2016 | 366 | ORIGIN-CLOSE | 51,868 | 47,703 | -0,598 | -7,832 | -0,635 | 98/88 | 357 | 53,965 |
| 2016 | 366 | ORIGIN-CLOSE-ROT | 48,462 | 45,181 | -3,199 | -10,253 | -7,065 | 84/89 | 366 | 57,033 |
| 2016 | 366 | ORIGIN-OPEN | 46,978 | 43,665 | -4,340 | -12,834 | -6,227 | 41/55 | 307 | 53,150 |
| 2016 | 366 | ORIGIN-OPEN-ROT | 49,551 | 46,341 | -0,118 | -10,569 | -1,161 | 26/24 | 360 | 55,266 |
| 2016 | 366 | ORIGIN-CONFLICT | 46,932 | 43,282 | 0,000 | -13,006 | -7,765 | 0/0 | 366 | 53,068 |
| 2016 | 366 | ORIGIN-CONFLICT-ROT | 51,374 | 46,693 | 1,573 | -8,739 | 1,573 | 55/27 | 366 | 55,769 |
| 2017 | 365 | ORIGIN-CLOSE | 52,390 | 48,642 | -4,533 | -1,583 | -3,774 | 92/95 | 361 | 57,090 |
| 2017 | 365 | ORIGIN-CLOSE-ROT | 52,359 | 47,883 | -5,453 | -1,957 | -3,713 | 84/89 | 365 | 54,971 |
| 2017 | 365 | ORIGIN-OPEN | 49,136 | 46,084 | -8,460 | -5,130 | -10,760 | 80/85 | 365 | 54,969 |
| 2017 | 365 | ORIGIN-OPEN-ROT | 55,074 | 51,154 | -2,091 | 0,627 | 0,773 | 65/75 | 365 | 56,596 |
| 2017 | 365 | ORIGIN-CONFLICT | 53,403 | 50,084 | 0,000 | -1,412 | 2,324 | 0/0 | 365 | 53,403 |
| 2017 | 365 | ORIGIN-CONFLICT-ROT | 44,648 | 39,444 | -15,468 | -10,831 | -15,468 | 92/130 | 365 | 57,043 |
| 2018 | 365 | ORIGIN-CLOSE | 49,982 | 46,759 | -9,868 | -4,444 | -8,385 | 60/80 | 347 | 56,865 |
| 2018 | 365 | ORIGIN-CLOSE-ROT | 53,645 | 49,515 | -6,211 | -3,096 | -0,947 | 47/54 | 340 | 56,787 |
| 2018 | 365 | ORIGIN-OPEN | 51,545 | 49,005 | -8,188 | -3,466 | -3,684 | 68/85 | 343 | 56,012 |
| 2018 | 365 | ORIGIN-OPEN-ROT | 50,159 | 46,600 | -11,226 | -6,422 | -6,398 | 80/102 | 365 | 56,929 |
| 2018 | 365 | ORIGIN-CONFLICT | 55,632 | 52,343 | 0,000 | 0,961 | -2,073 | 0/0 | 365 | 55,632 |
| 2018 | 365 | ORIGIN-CONFLICT-ROT | 52,074 | 48,221 | -9,307 | -3,977 | -9,307 | 79/92 | 364 | 56,459 |
| 2019 | 365 | ORIGIN-CLOSE | 52,150 | 48,078 | -3,756 | -2,654 | -1,211 | 104/94 | 365 | 60,180 |
| 2019 | 365 | ORIGIN-CLOSE-ROT | 49,907 | 45,614 | -5,698 | -4,483 | -5,899 | 112/110 | 365 | 57,040 |
| 2019 | 365 | ORIGIN-OPEN | 49,663 | 45,364 | -6,352 | -5,138 | -7,001 | 112/107 | 365 | 51,935 |
| 2019 | 365 | ORIGIN-OPEN-ROT | 50,823 | 46,816 | -1,984 | -5,219 | -5,401 | 51/44 | 365 | 52,105 |
| 2019 | 365 | ORIGIN-CONFLICT | 48,995 | 44,369 | 0,000 | -7,324 | -12,835 | 0/0 | 365 | 51,005 |
| 2019 | 365 | ORIGIN-CONFLICT-ROT | 56,242 | 52,588 | 2,035 | 2,073 | 2,035 | 110/83 | 365 | 57,026 |
| 2020–21 | 731 | ORIGIN-CLOSE | 50,780 | 47,920 | -10,352 | -4,900 | -1,465 | 108/160 | 731 | 57,362 |
| 2020–21 | 731 | ORIGIN-CLOSE-ROT | 48,623 | 45,380 | -13,733 | -7,587 | -5,748 | 123/191 | 731 | 57,981 |
| 2020–21 | 731 | ORIGIN-OPEN | 47,951 | 46,162 | -13,566 | -8,163 | -5,285 | 162/209 | 730 | 57,778 |
| 2020–21 | 731 | ORIGIN-OPEN-ROT | 50,372 | 48,363 | -10,246 | -6,052 | -0,343 | 115/156 | 727 | 57,362 |
| 2020–21 | 731 | ORIGIN-CONFLICT | 57,362 | 54,311 | 0,000 | 1,056 | -0,122 | 0/0 | 731 | 57,362 |
| 2020–21 | 731 | ORIGIN-CONFLICT-ROT | 53,231 | 50,339 | -8,440 | -4,192 | -8,440 | 139/167 | 731 | 58,305 |

## Verdict

- ORIGIN-CLOSE 2019 : 52,150 % vs LAST 48,995 %, COUNT8 50,239 % et rotation 49,907 %. Malgré un plafond diagnostique de 60,180 % sur 365/365 origines soutenues, les bornes de gain sont −3,756 / −2,654 / −1,211 pp. 104 réparations et 94 dégradations (classe0 65/35, classe1 39/59). Le savoir rétrospectif sur les cellules ne se transforme pas en prédicteur.
- 2020–21 : ORIGIN-CLOSE 50,780 % contre LAST 57,362 %, COUNT8 52,992 % et rotation 48,623 %, 108R/160D (58/60 et 50/100). Borne −10,352 / −4,900 / −1,465 pp ; support 731/731 mais cap 57,362. ORIGIN-OPEN 47,951 % (162R/209D), 730/731 double support ; forte asymétrie par classe.
- ORIGIN-CONFLICT est exactement LAST en décisions sur les **six** fenêtres même si les codes changent. La seule borne positive simultanément vs LAST et COUNT8 est sa **rotation 2019** (56,242 %, +2,035/+2,073 pp). Le bras véritable n'a alors aucune modification de décision. Le contrôle négatif empêche une interprétation flatteuse.
- Sur 36 nouveaux scores : 6 bornes positives LAST, 4 COUNT8, 1 simultanément (placebo), 6 alias LAST, aucun score ≥60 %, un cap double ≥60 %, aucun récent. Aucun gain transporté, aucune promotion. Distinction : appui TRAIN/CAL presque complet n'est pas preuve que les changements de direction soient fiables ; aucun coût d'exécution ou rendement financier déduit.

Rejouer `node run.js FICHIER_D1_BORNE_2012_2021.csv` avec les 3654 lignes épinglées ; empreinte contrôlée à l'entrée. Aucun prix, vecteur individuel ni poids publié.

**Contre-audit du support** — [Diagnostic de conflit ordinal](../../../research/glass_ceiling/20261231_prior_close_conflict_support/REPORT.md) : zéro conflit réel sur toutes les partitions, rotation crée 1 949 termes conflictuels (mots DEV recouvrants). Le placebo ne conserve donc pas le support du mécanisme. Alias LAST expliqué sans ajuster un seul paramètre. Les métriques précédentes restent inchangées.
