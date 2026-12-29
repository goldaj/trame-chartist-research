# J+1 — stabilité de la réparation entre sous-époques TRAIN

**Résultat négatif ; aucune promotion.** [Préenregistrement](PREREG.md) et [correction de conformité](AMENDMENT.md). Le premier calcul utilisait le signe brut comme référence au lieu de LAST ajusté ; ses 36 scores sont **invalides** et retenus dans [l'audit](INVALID_RAW_REFERENCE.json), hors compteur. La correction est exclusivement sémantique, sans retouche des seuils. Les 360/360 BA parent sont identiques ; six fenêtres, 36 nouveaux scores valides, soit 396 évaluations/rejeux. Deux exécutions identiques octet pour octet (17.437 et 18.237 s) sur la série historique admise, 60 106 fixtures parent, 116 préfixes, 12 assertions d'inclusion des quorums (deux par fenêtre). Données 2012–2021 seulement, réserve fermée. Le code teste la fréquence normalisée par classe dans chaque partie TRAIN sans recalage sur CAL ou MONITOR.

## Résultats en %

| Fenêtre | Bras | BA | Borne absolue | b vs LAST | b vs COUNT | b vs témoin décalé | R/D vs LAST | Interventions |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2015–2016 | ERA2-ANY | 53,432 | 48,550 | 0,739 | -7,111 | -6,371 | 170/136 | 306 |
| 2015–2016 | ERA2-QUORUM3 | 49,307 | 46,027 | -0,201 | -9,191 | -12,190 | 74/57 | 131 |
| 2015–2016 | ERA3-ANY | 52,350 | 47,962 | 1,106 | -7,056 | -5,188 | 132/103 | 235 |
| 2015–2016 | ERA3-QUORUM3 | 47,364 | 43,416 | 0,528 | -13,178 | -13,483 | 32/21 | 53 |
| 2015–2016 | ERA2-SHIFT7 | 56,673 | 52,548 | 4,388 | -3,590 | 0,000 | 198/152 | 350 |
| 2015–2016 | ERA3-SHIFT7 | 54,248 | 50,468 | 2,886 | -5,909 | 0,000 | 179/141 | 320 |
| 2016–2017 | ERA2-ANY | 50,385 | 45,568 | -2,862 | -10,981 | -6,453 | 103/102 | 205 |
| 2016–2017 | ERA2-QUORUM3 | 47,784 | 44,274 | -2,777 | -11,981 | -9,845 | 28/31 | 59 |
| 2016–2017 | ERA3-ANY | 47,582 | 43,148 | -4,685 | -12,798 | -7,915 | 70/78 | 148 |
| 2016–2017 | ERA3-QUORUM3 | 46,658 | 43,747 | -2,600 | -12,649 | -8,362 | 14/20 | 34 |
| 2016–2017 | ERA2-SHIFT7 | 51,245 | 47,852 | -2,181 | -9,072 | 0,000 | 168/162 | 330 |
| 2016–2017 | ERA3-SHIFT7 | 49,707 | 45,018 | -2,717 | -11,760 | 0,000 | 102/81 | 183 |
| 2017–2018 | ERA2-ANY | 50,666 | 47,207 | -8,311 | -2,900 | 1,013 | 140/164 | 304 |
| 2017–2018 | ERA2-QUORUM3 | 50,743 | 46,612 | -7,910 | -2,452 | -0,536 | 80/106 | 186 |
| 2017–2018 | ERA3-ANY | 49,897 | 46,229 | -8,144 | -3,381 | -4,316 | 71/103 | 174 |
| 2017–2018 | ERA3-QUORUM3 | 50,314 | 46,770 | -5,846 | -4,129 | -3,107 | 12/31 | 43 |
| 2017–2018 | ERA2-SHIFT7 | 45,831 | 42,342 | -12,751 | -8,956 | 0,000 | 134/165 | 299 |
| 2017–2018 | ERA3-SHIFT7 | 50,791 | 46,878 | -5,675 | -2,929 | 0,000 | 14/30 | 44 |
| 2018–2019 | ERA2-ANY | 45,897 | 41,972 | -16,512 | -10,539 | -1,566 | 131/166 | 297 |
| 2018–2019 | ERA2-QUORUM3 | 53,397 | 50,401 | -5,242 | 0,105 | 3,524 | 43/51 | 94 |
| 2018–2019 | ERA3-ANY | 50,077 | 46,519 | -10,087 | -4,549 | -2,177 | 45/65 | 110 |
| 2018–2019 | ERA3-QUORUM3 | 53,718 | 50,269 | -3,540 | -1,216 | 0,548 | 3/10 | 13 |
| 2018–2019 | ERA2-SHIFT7 | 44,368 | 41,153 | -17,693 | -11,998 | 0,000 | 162/203 | 365 |
| 2018–2019 | ERA3-SHIFT7 | 46,756 | 43,314 | -15,175 | -9,617 | 0,000 | 156/188 | 344 |
| 2019–2020 | ERA2-ANY | 52,218 | 47,895 | -5,043 | -1,120 | 0,563 | 167/156 | 323 |
| 2019–2020 | ERA2-QUORUM3 | 49,259 | 43,779 | -7,199 | -5,399 | -3,312 | 94/94 | 188 |
| 2019–2020 | ERA3-ANY | 49,575 | 45,785 | -5,927 | -3,448 | -3,793 | 116/115 | 231 |
| 2019–2020 | ERA3-QUORUM3 | 47,582 | 41,606 | -5,501 | -8,746 | -6,061 | 34/39 | 73 |
| 2019–2020 | ERA2-SHIFT7 | 46,520 | 41,340 | -10,150 | -7,728 | 0,000 | 119/127 | 246 |
| 2019–2020 | ERA3-SHIFT7 | 47,700 | 43,414 | -6,055 | -7,905 | 0,000 | 56/60 | 116 |
| 2020–2022 | ERA2-ANY | 46,625 | 43,304 | -16,829 | -10,754 | 1,507 | 244/324 | 568 |
| 2020–2022 | ERA2-QUORUM3 | 54,390 | 51,486 | -6,373 | -1,288 | 6,704 | 95/121 | 216 |
| 2020–2022 | ERA3-ANY | 50,734 | 47,641 | -10,823 | -4,857 | 3,726 | 153/204 | 357 |
| 2020–2022 | ERA3-QUORUM3 | 56,605 | 53,582 | -2,099 | 0,340 | 8,151 | 17/24 | 41 |
| 2020–2022 | ERA2-SHIFT7 | 42,638 | 39,534 | -20,933 | -15,222 | 0,000 | 315/416 | 731 |
| 2020–2022 | ERA3-SHIFT7 | 42,512 | 39,418 | -21,057 | -15,308 | 0,000 | 314/416 | 730 |

5/36 b positives contre LAST (dont 3/24 réels) ; 0/36 contre LAST et COUNT ; 0/36 BA nominales ≥60 %, 0/36 bornes absolues ≥60 %. Aucune indépendance supposée entre les quinze têtes. Les b vs décalage sont appariées à l'ANY de la même partition, pas un placebo de quorum égal ; ne pas leur donner une interprétation causale. En 2020–21, ERA3-QUORUM3 intervient seulement 41 fois (12R/7D classe 0, 5R/17D classe 1), BA 56,605 % contre LAST 57,362 %, borne comparative −2,099 points, contre COUNT +0,340 mais insuffisant ; ERA2-ANY 46,625 %, 568 interventions ; le quorum restreint les erreurs, sans procurer les bonnes corrections de façon prospective. Les décalages donnent une quasi-inversion de LAST dans la fenêtre récente (731/730 interventions), non preuve d'un signal stable. 2015 certains bras positifs vs LAST mais tous sous COUNT ; les critères ne se transportent pas. Le mécanisme de réparation conditionnel sur plusieurs époques n'ouvre pas le plafond. Prochain axe : chercher une source indépendante de sélectivité minoritaire plutôt que raffiner le quorum des mêmes têtes.

[Code](run.js) · [Mesures agrégées](metrics.json). Aucun retour brut ou décision individuelle publié.

## Contrôle de sémantique complémentaire

[L'audit exact de LAST](../20261229_d1_last_semantics_audit/REPORT.md) confirme que la tête ajustée inverse le signe brut en 2018 et 2020–21 (1 096/2 557 cibles), ce qui explique pourquoi la version invalide n'était pas un ensemble d'interventions du même modèle. Aucune valeur du présent résultat corrigé n'est modifiée.
