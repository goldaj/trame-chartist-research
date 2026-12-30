# Décodeur continu des barycentres temporels J+1

**Conclusion : le retrait de la quantification ne suffit pas.** La régression logistique équilibrée sur la valeur continue n'améliore pas les références de manière robuste. [Préenregistrement](PREREGISTRATION.md). Réserve 2022–2026 fermée.

## Méthode et contrôles
Même série et mêmes six fenêtres que le parent barycentre. Valeur continue de différence des centres, normalisée par sept, séparation absolue, état masse absente, et contraste de masse BAG normalisé. Le signe courant et les interactions prévues sont inclus, COUNT centré en témoin, LR-JOINT ajoute le produit centre×BAG. LR-REV, LR-ROT, LR-LAG7 modifient seulement l'axe du centre. Moyenne et écart-type sur TRAIN seulement. 500 pas de gradient à 0,1, perte logistique équilibrée par classe et L2=0,01 hors intercept. Seuil 0,5, égalité0. Les probabilités sont équilibrées par classe et non une estimation de la prévalence brute. CAL n'intervient pas dans ces têtes. Aucun seuil retenu après MONITOR. Le maximum de gradient final sur 48 fits est 0,000715577, sous la garde numérique0,002 ; ce contrôle n'est pas une preuve d'optimalité exacte ni de généralisation.

66/66 BA du parent reproduites. 48 nouveaux fits, 114 scores/rejeux. 6 561 mots synthétiques du parent, 116 préfixes discrets et continus et 116 perturbations futures (prix cible modifié hors du préfixe, code invariant). Deux calculs identiques : 42.972 et 45.126 s, empreinte FNV JSON 12965daeddb122c8. Les six fenêtres vérifient LR-CENTRE = LR-REV exactement jusqu'aux probabilités (différence maximale 0). L'inversion temporelle change seulement le signe de deux colonnes standardisées (centre, centre×signe) ; séparation et absence restent identiques. La pénalité isotrope ne distingue pas ces deux orientations, ce n'est pas un témoin indépendant. Code Node reproductible avec CSV tronqué à2021, empreinte contrôlée, aucun raw publié.

| Fenêtre | Modèle | BA (%) | b LAST (pp) | b COUNT8 (pp) | R/D | NLL équilibrée | Brier équilibré |
|---|---|---:|---:|---:|---:|---:|---:|
| 2015 | LR-LAST | 44,059 | 0,000 | -17,382 | 0/0 | 0.699208 | 0.253028 |
| 2015 | LR-COUNT | 47,827 | 0,066 | -12,845 | 51/40 | 0.695371 | 0.251104 |
| 2015 | LR-BAG | 51,683 | 3,604 | -7,878 | 59/34 | 0.690741 | 0.248784 |
| 2015 | LR-CENTRE | 44,059 | -0,549 | -17,350 | 2/2 | 0.702868 | 0.254821 |
| 2015 | LR-JOINT | 55,391 | 6,315 | -4,489 | 87/47 | 0.691542 | 0.249136 |
| 2015 | LR-REV | 44,059 | -0,549 | -17,350 | 2/2 | 0.702868 | 0.254821 |
| 2015 | LR-ROT | 46,849 | -2,058 | -13,121 | 69/60 | 0.708821 | 0.257700 |
| 2015 | LR-LAG7 | 44,657 | -3,676 | -16,535 | 36/34 | 0.700985 | 0.253902 |
| 2016 | LR-LAST | 46,932 | 0,000 | -13,006 | 0/0 | 0.696542 | 0.251697 |
| 2016 | LR-COUNT | 51,712 | 1,575 | -8,418 | 50/41 | 0.694549 | 0.250667 |
| 2016 | LR-BAG | 46,886 | -2,694 | -12,692 | 40/53 | 0.701018 | 0.253894 |
| 2016 | LR-CENTRE | 45,842 | -3,941 | -13,386 | 39/37 | 0.696478 | 0.251680 |
| 2016 | LR-JOINT | 48,159 | -3,652 | -11,741 | 73/72 | 0.702484 | 0.254625 |
| 2016 | LR-REV | 45,842 | -3,941 | -13,386 | 39/37 | 0.696478 | 0.251680 |
| 2016 | LR-ROT | 46,465 | -5,213 | -13,152 | 65/77 | 0.692669 | 0.249849 |
| 2016 | LR-LAG7 | 47,308 | -2,811 | -13,214 | 30/35 | 0.701646 | 0.253770 |
| 2017 | LR-LAST | 53,403 | 0,000 | -1,412 | 0/0 | 0.693030 | 0.249941 |
| 2017 | LR-COUNT | 52,192 | -5,594 | -3,646 | 77/72 | 0.693266 | 0.250053 |
| 2017 | LR-BAG | 51,158 | -5,264 | -3,764 | 42/62 | 0.696769 | 0.251774 |
| 2017 | LR-CENTRE | 54,218 | -3,837 | -1,026 | 107/103 | 0.690012 | 0.248424 |
| 2017 | LR-JOINT | 51,439 | -6,685 | -3,567 | 91/93 | 0.693032 | 0.249934 |
| 2017 | LR-REV | 54,218 | -3,837 | -1,026 | 107/103 | 0.690012 | 0.248424 |
| 2017 | LR-ROT | 53,353 | -4,586 | -1,556 | 100/117 | 0.689342 | 0.248140 |
| 2017 | LR-LAG7 | 51,697 | -6,209 | -2,740 | 77/90 | 0.689563 | 0.248395 |
| 2018 | LR-LAST | 55,632 | 0,000 | 0,961 | 0/0 | 0.692137 | 0.249495 |
| 2018 | LR-COUNT | 46,529 | -13,338 | -9,522 | 69/102 | 0.693883 | 0.250412 |
| 2018 | LR-BAG | 53,918 | -4,535 | -0,991 | 33/40 | 0.689568 | 0.248237 |
| 2018 | LR-CENTRE | 53,897 | -7,054 | -2,125 | 68/75 | 0.690263 | 0.248558 |
| 2018 | LR-JOINT | 52,633 | -6,965 | -2,564 | 51/62 | 0.688474 | 0.247723 |
| 2018 | LR-REV | 53,897 | -7,054 | -2,125 | 68/75 | 0.690263 | 0.248558 |
| 2018 | LR-ROT | 52,332 | -7,703 | -3,039 | 50/62 | 0.694599 | 0.250711 |
| 2018 | LR-LAG7 | 51,368 | -8,327 | -3,316 | 56/71 | 0.693363 | 0.250107 |
| 2019 | LR-LAST | 48,995 | 0,000 | -7,324 | 0/0 | 0.693253 | 0.250053 |
| 2019 | LR-COUNT | 54,246 | -1,106 | -0,619 | 100/81 | 0.691377 | 0.249097 |
| 2019 | LR-BAG | 54,409 | 1,621 | -0,794 | 67/50 | 0.692273 | 0.249546 |
| 2019 | LR-CENTRE | 52,171 | -1,111 | -3,768 | 105/92 | 0.691859 | 0.249367 |
| 2019 | LR-JOINT | 53,516 | -0,464 | -1,366 | 116/99 | 0.691449 | 0.249078 |
| 2019 | LR-REV | 52,171 | -1,111 | -3,768 | 105/92 | 0.691859 | 0.249367 |
| 2019 | LR-ROT | 53,862 | 0,667 | -1,869 | 109/93 | 0.687529 | 0.247228 |
| 2019 | LR-LAG7 | 52,300 | -3,332 | -2,577 | 101/90 | 0.691263 | 0.248891 |
| 2020–21 | LR-LAST | 57,362 | 0,000 | 1,056 | 0/0 | 0.691685 | 0.249269 |
| 2020–21 | LR-COUNT | 50,093 | -11,540 | -6,901 | 152/196 | 0.694193 | 0.250507 |
| 2020–21 | LR-BAG | 54,328 | -5,912 | -1,357 | 87/93 | 0.693745 | 0.250291 |
| 2020–21 | LR-CENTRE | 50,531 | -10,455 | -6,052 | 138/175 | 0.694497 | 0.250669 |
| 2020–21 | LR-JOINT | 52,201 | -8,607 | -3,754 | 132/160 | 0.695554 | 0.251175 |
| 2020–21 | LR-REV | 50,531 | -10,455 | -6,052 | 138/175 | 0.694497 | 0.250669 |
| 2020–21 | LR-ROT | 54,285 | -5,699 | -2,159 | 89/109 | 0.692221 | 0.249524 |
| 2020–21 | LR-LAG7 | 53,584 | -6,772 | -3,341 | 103/128 | 0.690123 | 0.248483 |

## Interprétation

- LR-LAST reproduit les six vecteurs LAST. 2015 : LR-JOINT 55,391 contre LAST faible44,059, b+6,315 pp, mais COUNT8 55,274, b−4,489 pp. 2016, la tête joint retombe à48,159. 2019 LR-BAG54,409 (b+1,621 LAST mais−0,794 COUNT8), centre seul52,171 et rotation53,862. Aucune sélection de période favorable.
- 2020–21 LR-CENTRE50,531 contre MASS discret50,421 (126 décisions changées,69R57D, borne−1,687) et LAST57,362 (138R175D, b−10,455). LR-JOINT52,201 contre JOINT discret53,997 (51R61D, b−3,796) et LAST57,362 (132R160D, b−8,607). Pour ce dernier : classe0 34R101D, classe1 98R59D, asymétrie prononcée. LR-BAG54,328, LR-ROT54,285, LR-LAG7 53,584 ; tous sous LAST. Le meilleur modèle discret par séparation55,692 reste supérieur à ces têtes. Le modèle continu change réellement des réponses mais ne récupère pas les corrections nécessaires.
- LR-LAG7 en 2020–21 a NLL équilibrée0,690123, contre0,691685 LR-LAST, mais BA53,584 : nouveau cas où la qualité probabiliste et la décision divergent. Le gain de calibration n'efface pas 128 dommages pour103 réparations.
- 6/48 têtes ont une borne positive contre LAST (dont témoins COUNT/BAG/ROT), 0/48 contre LAST et COUNT8 ensemble, 0/48 atteignent60 %. Le maximum nominal57,362 est LR-LAST ; six alias LAST exacts. La symétrie REV double artificiellement le nombre de descriptions, pas les prévisions. Ce test n'exclut pas toute autre architecture continue, mais il ferme ce décodeur préenregistré. Ne pas réoptimiser les poids, seuils ou fenêtres.
