# Déclenchement causal d'un changement de décision par cellule — J+1

**Verdict : négatif, non promu.** Le plafond rétrospectif avec huit changements dépassait 60 %, mais la règle causale préenregistrée ne le reproduit pas. Réserve 2022–2026 fermée.

## Protocole et reproductibilité

[Protocole avant calcul](PROTOCOL.md), commit `e6c23524d07735bb8fce6fb51e8d5a9ef5bc5e94`. Mêmes lignes historiques, mêmes fenêtres et mêmes codes que le [diagnostic précédent](../20261230_d1_cell_switch_budget_oracle/REPORT.md). Les classes ne sont révélées qu'après la clôture du jeton évalué, avant prédiction suivante ; au décalage 1 l'origine précédente est révélée, au décalage 7 une origine plus ancienne. CUSUM compare la réponse révélée à la décision **courante** de sa cellule à la réception, pas à l'ancienne prédiction enregistrée. Poids de classe TRAIN fixes ; aucune statistique MONITOR dans le routage, la normalisation MONITOR ne sert qu'à l'évaluation. Les cellules recensées depuis MONITOR ne sont que l'index de stockage : décision et support reposent sur TRAIN/CAL, inconnues repli LAST. Deux seuils 3/6, minimum 5 retours depuis dernier changement, limite 8 globale. SHIFT7 réassocie au retour la classe de sept origines antérieures à la cellule observée ; CALROT tourne uniquement les classes servant à l'initialisation, pas les supports. Le gel est un témoin de capacité initiale.

`node run.js <csv D1 BTC limité aux lignes 1–3654>` ; le script refuse une empreinte différente. Deux résultats JSON identiques (16,554 s et 17,481 s dans le moteur JS hébergé), 26 825 fixtures de code héritées, 116 préfixes de caractéristiques, 442 contrôles exhaustifs de la capacité parent et **540 préfixes de décisions** (5 × 108). 12/12 BA LAST/COUNT reproduites ; 12/12 BA gelées et supports reproduisent exactement le budget zéro ancré. 108 scores (dont 12 gels), 12 replays des bases, soit 120 évaluations/rejeux ; ce ne sont pas 120 nouvelles grammaires indépendantes. Les bornes descriptives emploient 1 000 blocs bootstrap circulaires, 14 jours, même séquence de rééchantillonnage, quantile 5 % des écarts en points de BA.

## Résultat principal (2020–2021, 731 jours)

- LAST **57,362 %**, COUNT8 52,992 %. Support COUNT8 687/731, COMPACT 608/731. Les décisions gelées sont respectivement 49,484 % et 51,800 %.
- COUNT8 CUSUM6 : **52,364 %**, 47 réparations / 78 dégradations, huit bascules, borne −7,734 points à LAST, −4,291 à COUNT8, −1,024 au gel. Témoin SHIFT7-3 atteint 53,734 %, lui-même inférieur à LAST.
- COMPACT CUSUM3 : **54,836 %**, 127 réparations / 135 dégradations, huit bascules, bornes −6,206 LAST, −2,264 COUNT8 et −0,012 gel. Retour vrai retardé à sept origines 54,435 %. L'ancienne capacité ancrée à huit changements (62,470 %) n'est pas réalisable par cette règle ; le déficit est de 7,634 points. Le seuil 6 donne 51,916 %.
- 2019 : CUSUM3 COUNT8 50,792 %, COMPACT 48,431 %. Aucun transport favorable. Maximum causal 56,870 % en 2015 (COUNT8 CUSUM6), mais le gel y fait 57,668 % et la borne contre COUNT8 est −1,134. 9/108 bornes positives LAST, **0/108 positives à la fois contre LAST et COUNT8, 0/108 à 60 %**. Aucune promotion.

Les corrections a posteriori ne constituent pas une horloge détectable par cette accumulation d'erreurs. Le budget, les cellules et les poids préfixes ne suffisent pas : changer plusieurs fois une table qui se trompe ne produit pas automatiquement une meilleure décision. Ne pas ajuster seuils ou délai sur ces fenêtres. Le prochain axe doit apporter une information de régime réellement distincte, ou une attribution préalable de confiance, plutôt qu'une multiplication des changements rétrospectifs.

## Tableau exhaustif

BA en %, bornes en points. R/D face à LAST. CALROT et SHIFT7 sont des témoins, pas des candidats.

| Fenêtre | Partition | Règle | Support | Bascules | BA | R/D | b LAST | b COUNT8 | b gel |
|---|---|---|---|---:|---:|---|---:|---:|---:|
| 2015 | COUNT8 | FROZEN | 357/365 | 0 | 57,668 | 146/98 | 8,135 | -0,225 | 0,000 |
| 2015 | COUNT8 | CUSUM3 | 357/365 | 8 | 54,344 | 139/103 | 4,910 | -4,527 | -6,102 |
| 2015 | COUNT8 | CUSUM6 | 357/365 | 1 | 56,870 | 143/98 | 7,560 | -1,134 | -1,944 |
| 2015 | COUNT8 | LAG7-3 | 357/365 | 8 | 53,513 | 137/104 | 4,188 | -5,606 | -7,132 |
| 2015 | COUNT8 | LAG7-6 | 357/365 | 1 | 56,870 | 143/98 | 7,560 | -1,134 | -1,944 |
| 2015 | COUNT8 | CALROT3 | 357/365 | 8 | 51,735 | 114/87 | 1,050 | -8,158 | -11,423 |
| 2015 | COUNT8 | CALROT6 | 357/365 | 7 | 48,893 | 115/99 | -1,706 | -10,703 | -14,055 |
| 2015 | COUNT8 | SHIFT7-3 | 357/365 | 8 | 47,049 | 55/45 | -0,698 | -14,808 | -16,905 |
| 2015 | COUNT8 | SHIFT7-6 | 357/365 | 5 | 50,753 | 86/64 | 2,268 | -9,070 | -11,269 |
| 2015 | COMPACT | FROZEN | 310/365 | 0 | 48,449 | 86/68 | -0,637 | -12,065 | 0,000 |
| 2015 | COMPACT | CUSUM3 | 310/365 | 8 | 47,214 | 97/87 | -2,353 | -13,369 | -5,522 |
| 2015 | COMPACT | CUSUM6 | 310/365 | 7 | 46,684 | 93/84 | -2,722 | -14,043 | -5,317 |
| 2015 | COMPACT | LAG7-3 | 310/365 | 8 | 47,447 | 97/86 | -2,107 | -13,013 | -5,211 |
| 2015 | COMPACT | LAG7-6 | 310/365 | 7 | 45,603 | 92/87 | -4,092 | -15,670 | -6,642 |
| 2015 | COMPACT | CALROT3 | 310/365 | 8 | 50,505 | 117/95 | 0,297 | -9,456 | -2,635 |
| 2015 | COMPACT | CALROT6 | 310/365 | 7 | 46,915 | 95/86 | -2,381 | -13,521 | -5,685 |
| 2015 | COMPACT | SHIFT7-3 | 310/365 | 8 | 46,833 | 87/78 | -2,685 | -14,454 | -6,750 |
| 2015 | COMPACT | SHIFT7-6 | 310/365 | 4 | 48,845 | 63/46 | 0,706 | -12,299 | -3,617 |
| 2016 | COUNT8 | FROZEN | 339/366 | 0 | 51,447 | 107/96 | -0,685 | -6,710 | 0,000 |
| 2016 | COUNT8 | CUSUM3 | 339/366 | 8 | 48,736 | 82/81 | -4,554 | -12,619 | -7,829 |
| 2016 | COUNT8 | CUSUM6 | 339/366 | 3 | 50,128 | 101/90 | -2,018 | -8,270 | -3,430 |
| 2016 | COUNT8 | LAG7-3 | 339/366 | 8 | 48,901 | 86/85 | -4,588 | -12,837 | -8,000 |
| 2016 | COUNT8 | LAG7-6 | 339/366 | 3 | 49,890 | 100/90 | -2,510 | -8,405 | -3,801 |
| 2016 | COUNT8 | CALROT3 | 339/366 | 8 | 47,592 | 52/61 | -3,851 | -12,796 | -7,869 |
| 2016 | COUNT8 | CALROT6 | 339/366 | 5 | 47,482 | 56/62 | -3,498 | -12,263 | -7,729 |
| 2016 | COUNT8 | SHIFT7-3 | 339/366 | 7 | 51,832 | 95/81 | -1,014 | -8,110 | -3,435 |
| 2016 | COUNT8 | SHIFT7-6 | 339/366 | 3 | 52,482 | 110/95 | -0,418 | -7,249 | -2,533 |
| 2016 | COMPACT | FROZEN | 318/366 | 0 | 50,980 | 141/142 | -1,625 | -8,520 | 0,000 |
| 2016 | COMPACT | CUSUM3 | 318/366 | 8 | 49,441 | 94/89 | -2,000 | -10,621 | -5,261 |
| 2016 | COMPACT | CUSUM6 | 318/366 | 5 | 49,130 | 112/109 | -3,019 | -10,601 | -5,850 |
| 2016 | COMPACT | LAG7-3 | 318/366 | 8 | 49,286 | 95/91 | -2,400 | -10,677 | -5,645 |
| 2016 | COMPACT | LAG7-6 | 318/366 | 5 | 50,018 | 116/111 | -1,858 | -9,516 | -4,842 |
| 2016 | COMPACT | CALROT3 | 318/366 | 8 | 46,767 | 76/76 | -4,582 | -12,835 | -8,472 |
| 2016 | COMPACT | CALROT6 | 318/366 | 3 | 49,130 | 86/74 | -2,556 | -9,957 | -6,177 |
| 2016 | COMPACT | SHIFT7-3 | 318/366 | 8 | 50,293 | 83/72 | -0,413 | -8,957 | -5,042 |
| 2016 | COMPACT | SHIFT7-6 | 318/366 | 3 | 50,339 | 83/77 | -0,704 | -9,525 | -4,929 |
| 2017 | COUNT8 | FROZEN | 322/365 | 0 | 45,018 | 97/125 | -14,565 | -7,483 | 0,000 |
| 2017 | COUNT8 | CUSUM3 | 322/365 | 8 | 49,642 | 75/82 | -9,605 | -5,106 | 0,501 |
| 2017 | COUNT8 | CUSUM6 | 322/365 | 8 | 47,707 | 74/88 | -10,937 | -6,068 | -1,073 |
| 2017 | COUNT8 | LAG7-3 | 322/365 | 8 | 48,720 | 76/87 | -10,495 | -6,181 | -0,119 |
| 2017 | COUNT8 | LAG7-6 | 322/365 | 8 | 47,031 | 77/93 | -11,764 | -6,551 | -1,588 |
| 2017 | COUNT8 | CALROT3 | 322/365 | 8 | 47,093 | 57/69 | -10,968 | -7,904 | -2,881 |
| 2017 | COUNT8 | CALROT6 | 322/365 | 8 | 43,819 | 47/83 | -14,384 | -10,818 | -6,610 |
| 2017 | COUNT8 | SHIFT7-3 | 322/365 | 8 | 49,271 | 61/78 | -9,045 | -4,067 | -0,358 |
| 2017 | COUNT8 | SHIFT7-6 | 322/365 | 3 | 48,428 | 73/89 | -10,089 | -4,142 | -0,352 |
| 2017 | COMPACT | FROZEN | 320/365 | 0 | 51,776 | 88/89 | -6,854 | -2,968 | 0,000 |
| 2017 | COMPACT | CUSUM3 | 320/365 | 8 | 54,403 | 69/60 | -3,619 | -0,768 | -0,460 |
| 2017 | COMPACT | CUSUM6 | 320/365 | 5 | 52,036 | 97/102 | -7,237 | -3,124 | -2,103 |
| 2017 | COMPACT | LAG7-3 | 320/365 | 8 | 55,309 | 73/61 | -2,664 | 0,008 | 0,440 |
| 2017 | COMPACT | LAG7-6 | 320/365 | 5 | 51,683 | 98/105 | -7,703 | -3,689 | -2,736 |
| 2017 | COMPACT | CALROT3 | 320/365 | 8 | 48,997 | 46/53 | -8,678 | -5,279 | -6,735 |
| 2017 | COMPACT | CALROT6 | 320/365 | 5 | 52,880 | 40/46 | -3,971 | -2,532 | -4,244 |
| 2017 | COMPACT | SHIFT7-3 | 320/365 | 8 | 55,600 | 53/43 | -2,020 | 0,228 | -0,614 |
| 2017 | COMPACT | SHIFT7-6 | 320/365 | 3 | 54,510 | 69/60 | -3,262 | -0,991 | -0,569 |
| 2018 | COUNT8 | FROZEN | 349/365 | 0 | 51,400 | 122/137 | -12,050 | -6,603 | 0,000 |
| 2018 | COUNT8 | CUSUM3 | 349/365 | 8 | 54,340 | 61/66 | -5,470 | -1,938 | -2,124 |
| 2018 | COUNT8 | CUSUM6 | 349/365 | 5 | 52,527 | 87/98 | -9,774 | -4,469 | -2,136 |
| 2018 | COUNT8 | LAG7-3 | 349/365 | 8 | 54,050 | 62/68 | -6,009 | -2,356 | -2,092 |
| 2018 | COUNT8 | LAG7-6 | 349/365 | 5 | 52,527 | 90/101 | -10,075 | -4,550 | -1,913 |
| 2018 | COUNT8 | CALROT3 | 349/365 | 8 | 52,775 | 65/75 | -7,132 | -3,127 | -3,616 |
| 2018 | COUNT8 | CALROT6 | 349/365 | 4 | 53,229 | 77/85 | -7,368 | -2,722 | -2,344 |
| 2018 | COUNT8 | SHIFT7-3 | 349/365 | 8 | 53,571 | 49/56 | -4,953 | -1,826 | -3,517 |
| 2018 | COUNT8 | SHIFT7-6 | 349/365 | 4 | 52,586 | 74/84 | -7,913 | -4,472 | -2,986 |
| 2018 | COMPACT | FROZEN | 272/365 | 0 | 48,938 | 98/122 | -14,877 | -8,670 | 0,000 |
| 2018 | COMPACT | CUSUM3 | 272/365 | 8 | 46,103 | 85/119 | -17,234 | -11,152 | -7,677 |
| 2018 | COMPACT | CUSUM6 | 272/365 | 5 | 50,303 | 65/84 | -11,173 | -6,042 | -1,877 |
| 2018 | COMPACT | LAG7-3 | 272/365 | 8 | 45,824 | 84/119 | -17,535 | -11,254 | -7,579 |
| 2018 | COMPACT | LAG7-6 | 272/365 | 5 | 51,131 | 68/84 | -10,139 | -5,229 | -0,858 |
| 2018 | COMPACT | CALROT3 | 272/365 | 8 | 48,169 | 77/103 | -14,711 | -8,333 | -6,830 |
| 2018 | COMPACT | CALROT6 | 272/365 | 5 | 50,314 | 66/85 | -11,051 | -5,909 | -3,157 |
| 2018 | COMPACT | SHIFT7-3 | 272/365 | 8 | 49,371 | 62/84 | -11,935 | -7,095 | -3,742 |
| 2018 | COMPACT | SHIFT7-6 | 272/365 | 2 | 47,916 | 89/117 | -15,557 | -9,882 | -2,388 |
| 2019 | COUNT8 | FROZEN | 315/365 | 0 | 46,984 | 103/110 | -8,531 | -7,693 | 0,000 |
| 2019 | COUNT8 | CUSUM3 | 315/365 | 8 | 50,792 | 78/70 | -3,184 | -5,488 | -1,235 |
| 2019 | COUNT8 | CUSUM6 | 315/365 | 8 | 47,267 | 104/110 | -7,275 | -7,429 | -3,579 |
| 2019 | COUNT8 | LAG7-3 | 315/365 | 8 | 50,526 | 79/72 | -3,172 | -5,703 | -1,604 |
| 2019 | COUNT8 | LAG7-6 | 315/365 | 8 | 46,718 | 104/112 | -7,598 | -7,889 | -3,910 |
| 2019 | COUNT8 | CALROT3 | 315/365 | 8 | 52,418 | 65/53 | -1,053 | -3,902 | -1,208 |
| 2019 | COUNT8 | CALROT6 | 315/365 | 7 | 48,909 | 47/49 | -3,899 | -7,835 | -4,408 |
| 2019 | COUNT8 | SHIFT7-3 | 315/365 | 8 | 52,033 | 95/86 | -2,569 | -1,406 | 0,694 |
| 2019 | COUNT8 | SHIFT7-6 | 315/365 | 3 | 50,389 | 109/105 | -4,624 | -3,267 | 0,648 |
| 2019 | COMPACT | FROZEN | 311/365 | 0 | 45,803 | 106/118 | -8,891 | -9,436 | 0,000 |
| 2019 | COMPACT | CUSUM3 | 311/365 | 8 | 48,431 | 68/69 | -4,730 | -7,919 | -2,771 |
| 2019 | COMPACT | CUSUM6 | 311/365 | 8 | 46,751 | 93/101 | -7,640 | -9,344 | -3,362 |
| 2019 | COMPACT | LAG7-3 | 311/365 | 8 | 48,198 | 71/73 | -5,025 | -8,267 | -3,201 |
| 2019 | COMPACT | LAG7-6 | 311/365 | 8 | 47,034 | 95/102 | -6,932 | -8,694 | -3,022 |
| 2019 | COMPACT | CALROT3 | 311/365 | 8 | 46,588 | 59/66 | -6,644 | -10,083 | -4,669 |
| 2019 | COMPACT | CALROT6 | 311/365 | 8 | 44,610 | 60/74 | -8,191 | -11,787 | -6,389 |
| 2019 | COMPACT | SHIFT7-3 | 311/365 | 8 | 48,212 | 76/80 | -6,144 | -7,215 | -2,810 |
| 2019 | COMPACT | SHIFT7-6 | 311/365 | 4 | 47,581 | 87/93 | -6,907 | -7,267 | -2,905 |
| 2020–2021 | COUNT8 | FROZEN | 687/731 | 0 | 49,484 | 159/210 | -12,573 | -8,187 | 0,000 |
| 2020–2021 | COUNT8 | CUSUM3 | 687/731 | 8 | 51,102 | 115/158 | -10,554 | -5,526 | -4,202 |
| 2020–2021 | COUNT8 | CUSUM6 | 687/731 | 8 | 52,364 | 47/78 | -7,734 | -4,291 | -1,024 |
| 2020–2021 | COUNT8 | LAG7-3 | 687/731 | 8 | 50,927 | 115/159 | -10,503 | -5,622 | -4,286 |
| 2020–2021 | COUNT8 | LAG7-6 | 687/731 | 8 | 51,488 | 46/83 | -8,934 | -5,318 | -1,776 |
| 2020–2021 | COUNT8 | CALROT3 | 687/731 | 8 | 49,769 | 133/187 | -11,940 | -7,033 | -6,057 |
| 2020–2021 | COUNT8 | CALROT6 | 687/731 | 8 | 51,129 | 79/121 | -9,456 | -5,711 | -3,125 |
| 2020–2021 | COUNT8 | SHIFT7-3 | 687/731 | 8 | 53,734 | 112/136 | -7,377 | -2,922 | 1,374 |
| 2020–2021 | COUNT8 | SHIFT7-6 | 687/731 | 8 | 47,238 | 156/228 | -14,878 | -9,764 | -5,096 |
| 2020–2021 | COMPACT | FROZEN | 608/731 | 0 | 51,800 | 104/143 | -8,757 | -5,459 | 0,000 |
| 2020–2021 | COMPACT | CUSUM3 | 608/731 | 8 | 54,836 | 127/135 | -6,206 | -2,264 | -0,012 |
| 2020–2021 | COMPACT | CUSUM6 | 608/731 | 8 | 51,916 | 98/131 | -8,929 | -5,312 | -2,554 |
| 2020–2021 | COMPACT | LAG7-3 | 608/731 | 8 | 54,435 | 128/139 | -6,803 | -2,797 | -0,530 |
| 2020–2021 | COMPACT | LAG7-6 | 608/731 | 8 | 52,042 | 96/128 | -8,933 | -5,246 | -2,487 |
| 2020–2021 | COMPACT | CALROT3 | 608/731 | 8 | 53,148 | 109/132 | -7,844 | -4,094 | -1,823 |
| 2020–2021 | COMPACT | CALROT6 | 608/731 | 8 | 51,352 | 113/146 | -9,472 | -5,860 | -3,211 |
| 2020–2021 | COMPACT | SHIFT7-3 | 608/731 | 8 | 52,845 | 157/191 | -8,419 | -3,713 | -2,279 |
| 2020–2021 | COMPACT | SHIFT7-6 | 608/731 | 7 | 50,375 | 144/192 | -11,190 | -6,550 | -3,568 |

[Métriques agrégées](metrics.json) · [Code](run.js). Aucun prix, vecteur individuel ou paramètre de trading exporté.
