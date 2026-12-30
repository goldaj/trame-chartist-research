# Rétroaction causale par cellule sous budget — H+1

**Verdict : négatif, non promu.** Les changements de décision à dates rétrospectivement choisies ne deviennent pas détectables en observant les erreurs passées. Pas d'ouverture de la réserve 2022–2026.

[Protocole avant calcul](PROTOCOL.md), commit `1f8965a4f4488ed38f353a57837ce13a8734ae5c`. Même menu de 83 décisions, mêmes 16 SHA, TRAIN 4 215, CAL 4 416, deux fenêtres MONITOR 1 335 heures chacune. COUNT utilise le nombre de votes positifs du menu, non le COUNT8 de comparaison. Chaque fenêtre démarre sur la seule CAL de 2018 ; aucune mise à jour des mois intermédiaires. Le retour après clôture compare la classe révélée à la décision courante de sa cellule à la réception. Cumul unilatéral pondéré TRAIN, seuil 3 ou 6, minimum cinq observations et budget total huit changements. Retours décalés de 1 ou 7 origines ; CALROT7 réinitialise selon la CAL tournée, SHIFT7 associe une classe antérieure de sept origines à la cellule observée. Ne pas traiter les témoins comme candidats.

166/166 BA parentes et 4/4 décisions gelées (scores et supports) identiques au [budget zéro ancré](../20261230_h1_cell_switch_budget_oracle/REPORT.md). 36 nouveaux scores dont 4 gels +166 replays =202 évaluations/rejeux, pas 202 grammaires indépendantes. 16 SHA vérifiés ; 364 préfixes des caractéristiques, 442 contrôles DP hérités, 180 préfixes des décisions. Deux exécutions identiques 11,099 et 11,036 s ; SHA-256 `a2f3c6cf8b5a1b83944f6e51b02883737cf91b343d13aeffbdd37201c9e2a441`. Bootstrap apparié 1 000 blocs circulaires de 24 heures ; borne descriptive quantile 5 %.

## Résultat

- **COUNT** : support 1301/1335 puis 1315/1335. 2019 août–septembre : CUSUM6 55,798 %, 125 réparations/113 dommages, borne −1,162 point LAST/−1,502 COUNT8/−1,397 gel ; huit bascules. Gel 55,574 %, LAST 54,954 %. Novembre–décembre : CUSUM6 56,583 %, 80R86D, borne −1,897 LAST/−1,925 COUNT8/−2,576 gel. Le gel fait 57,754 %, LAST 57,019 %. Le plafond ancré à huit était 60,331/61,164 %, non reproduit.
- **COMPACT** : support 971/1335 puis 1027/1335. CUSUM3 53,916/54,527 %, 143R159D/134R169D, huit changements dans les deux. Les sorties de CUSUM3 et LAG7-3 ont les mêmes scores et mêmes différences agrégées, pas de preuve de vecteurs identiques sur cette seule base. Le plafond rétrospectif libre de COMPACT ne garantit rien après ancrage CAL.
- Le meilleur score global est **58,612 %**, le témoin CALROT3 COUNT novembre–décembre, mais sa borne LAST est −0,281 point et sa borne au gel −1,144. Le meilleur vrai retour immédiat est CUSUM6 COUNT novembre–décembre 56,583 %, sous son gel. Même en autorisant le délai réel 7 : maximum 56,727 %, sous LAST de cette fenêtre.
- 0/36 à 60 %, 0/36 borne positive LAST, 0/36 LAST+COUNT8. Les seuils ont généralement consommé le budget entier sans gain robuste. Concorde avec le [test J+1](../20261230_d1_cell_switch_causal_feedback/REPORT.md). Ajouter un déclencheur d'information distinct plutôt que retuner ces seuils.

| Fenêtre | Partition | Règle | Support | Changements | BA (%) | R/D LAST | b LAST | b COUNT8 | b gel |
|---|---|---|---|---:|---:|---|---:|---:|---:|
| 2019AugSep | COUNT | FROZEN | 1301/1335 | 0 | 55,574 | 46/40 | -0,607 | -0,903 | 0,000 |
| 2019AugSep | COUNT | CUSUM3 | 1301/1335 | 8 | 55,525 | 68/62 | -0,863 | -1,185 | -1,030 |
| 2019AugSep | COUNT | CUSUM6 | 1301/1335 | 8 | 55,798 | 125/113 | -1,162 | -1,502 | -1,397 |
| 2019AugSep | COUNT | LAG7-3 | 1301/1335 | 8 | 55,303 | 66/63 | -1,164 | -1,427 | -1,337 |
| 2019AugSep | COUNT | LAG7-6 | 1301/1335 | 8 | 56,013 | 127/112 | -0,818 | -1,210 | -1,088 |
| 2019AugSep | COUNT | CALROT3 | 1301/1335 | 8 | 54,089 | 180/201 | -3,284 | -3,536 | -3,771 |
| 2019AugSep | COUNT | CALROT6 | 1301/1335 | 8 | 54,343 | 215/228 | -3,204 | -3,528 | -3,775 |
| 2019AugSep | COUNT | SHIFT7-3 | 1301/1335 | 8 | 54,200 | 116/130 | -2,663 | -2,988 | -3,088 |
| 2019AugSep | COUNT | SHIFT7-6 | 1301/1335 | 8 | 54,193 | 147/162 | -3,297 | -3,711 | -3,701 |
| 2019AugSep | COMPACT | FROZEN | 971/1335 | 0 | 53,058 | 107/134 | -3,913 | -4,217 | 0,000 |
| 2019AugSep | COMPACT | CUSUM3 | 971/1335 | 8 | 53,916 | 143/159 | -3,228 | -3,554 | -0,443 |
| 2019AugSep | COMPACT | CUSUM6 | 971/1335 | 8 | 53,544 | 126/147 | -3,630 | -3,893 | -0,321 |
| 2019AugSep | COMPACT | LAG7-3 | 971/1335 | 8 | 53,916 | 143/159 | -3,228 | -3,554 | -0,443 |
| 2019AugSep | COMPACT | LAG7-6 | 971/1335 | 8 | 53,544 | 126/147 | -3,630 | -3,893 | -0,321 |
| 2019AugSep | COMPACT | CALROT3 | 971/1335 | 8 | 52,602 | 205/235 | -5,325 | -5,634 | -2,778 |
| 2019AugSep | COMPACT | CALROT6 | 971/1335 | 8 | 52,387 | 191/225 | -5,520 | -5,812 | -3,147 |
| 2019AugSep | COMPACT | SHIFT7-3 | 971/1335 | 8 | 52,993 | 127/156 | -4,177 | -4,443 | -1,087 |
| 2019AugSep | COMPACT | SHIFT7-6 | 971/1335 | 8 | 53,015 | 118/146 | -3,938 | -4,224 | -0,866 |
| 2019NovDec | COUNT | FROZEN | 1315/1335 | 0 | 57,754 | 53/44 | -0,425 | -0,399 | 0,000 |
| 2019NovDec | COUNT | CUSUM3 | 1315/1335 | 8 | 54,858 | 105/136 | -4,207 | -4,219 | -4,450 |
| 2019NovDec | COUNT | CUSUM6 | 1315/1335 | 8 | 56,583 | 80/86 | -1,897 | -1,925 | -2,576 |
| 2019NovDec | COUNT | LAG7-3 | 1315/1335 | 8 | 54,784 | 103/135 | -4,275 | -4,240 | -4,453 |
| 2019NovDec | COUNT | LAG7-6 | 1315/1335 | 8 | 56,727 | 82/86 | -1,731 | -1,749 | -2,401 |
| 2019NovDec | COUNT | CALROT3 | 1315/1335 | 8 | 58,612 | 150/131 | -0,281 | -0,264 | -1,144 |
| 2019NovDec | COUNT | CALROT6 | 1315/1335 | 8 | 56,853 | 135/138 | -2,085 | -2,010 | -2,944 |
| 2019NovDec | COUNT | SHIFT7-3 | 1315/1335 | 8 | 50,930 | 252/326 | -8,356 | -8,384 | -8,607 |
| 2019NovDec | COUNT | SHIFT7-6 | 1315/1335 | 8 | 54,494 | 154/191 | -4,558 | -4,560 | -5,084 |
| 2019NovDec | COMPACT | FROZEN | 1027/1335 | 0 | 53,861 | 100/143 | -5,070 | -5,089 | 0,000 |
| 2019NovDec | COMPACT | CUSUM3 | 1027/1335 | 8 | 54,527 | 134/169 | -4,723 | -4,731 | -0,416 |
| 2019NovDec | COMPACT | CUSUM6 | 1027/1335 | 7 | 54,313 | 115/152 | -4,593 | -4,555 | -0,295 |
| 2019NovDec | COMPACT | LAG7-3 | 1027/1335 | 8 | 54,527 | 134/169 | -4,723 | -4,731 | -0,416 |
| 2019NovDec | COMPACT | LAG7-6 | 1027/1335 | 7 | 54,239 | 114/152 | -4,663 | -4,688 | -0,305 |
| 2019NovDec | COMPACT | CALROT3 | 1027/1335 | 8 | 51,986 | 186/254 | -7,485 | -7,533 | -4,211 |
| 2019NovDec | COMPACT | CALROT6 | 1027/1335 | 8 | 51,866 | 177/246 | -7,642 | -7,639 | -4,458 |
| 2019NovDec | COMPACT | SHIFT7-3 | 1027/1335 | 8 | 53,889 | 130/173 | -5,133 | -5,204 | -1,053 |
| 2019NovDec | COMPACT | SHIFT7-6 | 1027/1335 | 8 | 53,782 | 127/171 | -5,451 | -5,466 | -1,213 |

[Métriques agrégées](METRICS.json) · [Code](run.py). Rejouer avec les quatre répertoires de données historiques autorisés du parent. Aucun prix ou vecteur individuel publié.
