# Stabilité chronologique du contraste direction/amplitude (J+1)

**Conclusion négative.** 60/60 BA parent reproduites ; 96 évaluations nouvelles, aucune borne inférieure strictement positive face à LAST, aucune face aux deux témoins, aucune BA ≥60 %. Les 34 sorties exactement LAST ne sont pas un gain indépendant. Les huit bornes positives contre COUNT8 ne suffisent pas.

## Protocole et reproductibilité

Voir [préenregistrement](PREREGISTRATION.md). Six fenêtres annuelles, dernière 2020–2021, TRAIN antérieur à CAL (année précédente), réserve 2022–2026 fermée. Masques définis avant calcul ; le décodeur est toujours celui de TRAIN entier, CAL ne réestime pas sa direction. HALF exige concordance des directions (pas un seuil supplémentaire de support dans chaque moitié) ; CAL exige concordance de direction, SUPPORT exige 5 observations de chaque classe dans CAL, ALL les trois. Repli LAST ajusté sur TRAIN, pas nécessairement le dernier signe brut. Les comparaisons portent sur toutes les dates, classes du lendemain. Bootstrap 1 000 blocs circulaires de 30 jours, quantile inférieur unilatéral 5 %, sans correction de multiplicité. Fixtures exhaustives 78125, 116 tests de préfixe, recomposition par cellule et contrôle des sous-ensembles de décisions. Deux exécutions V8 14.812s et 14.674s strictement identiques, FNV-1a 64 507c15a05095fe4a de JSON compact. [Code](run.js) et [agrégats](results.json), source de référence pré-2022 seule, aucune prédiction individuelle publiée.

## Diagnostic

- ASSOC 2019 : parent 54,279 % contre LAST 48,995 % et COUNT8 50,239 %. Les cellules 0 et 4 apportent respectivement +2,347 et +2,639 points, mais chacune contredit une moitié de TRAIN ; ALL ne couvre aucune date et revient à LAST.
- ASSOC récent : parent 49,297 % (168 réparations,224 dommages), ALL 52,857 % (98/112), borne contre LAST −7,346 points. La cellule 2 est éliminée, mais la cellule 6 passe tous les critères et détruit 4,505 points de BA (98 réparations de classe 1,112 dommages de classe 0).
- JOINT récent : ALL 54,233 %, 475/731 dates admises et 105/126 réparations/dommages, borne −6,962 points contre LAST (57,362 %) et −2,429 contre COUNT8. Les cellules 2 et 26 restent admises ; leurs contributions sont −1,734 et −1,395 points. Retirer la cellule 17 ne change que trois sorties et ne suffit pas.
- La rotation et le décalage sont des témoins, pas des preuves indépendantes du gain ; ASSOC-LAG7 ALL récent est exactement LAST. Le maximum observé est 57,362 %, un alias LAST.

La concordance historique ne protège donc pas d'un renversement de l'utilité conditionnelle. Ne pas réoptimiser les masques de cette famille à partir de ces observations. Recherche suivante : représentation indépendante ou source admissible nouvelle.

## Tableau complet des masques

BA et bornes en %, différences en points ; R/D contre LAST, retirées = nombre de décisions modifiées contre le parent sans masque. Le support n'est pas le nombre de bascules.

| Fenêtre | Code | Masque | BA | b LAST | b COUNT8 | Support | R/D | Retirées |
|---|---|---|---:|---:|---:|---:|---:|---:|
| 2015 | ASSOC | SUPPORT | 44,059 | 0,000 | -17,382 | 357/365 | 0/0 | 0 |
| 2015 | ASSOC | HALVES | 44,059 | 0,000 | -17,382 | 96/365 | 0/0 | 0 |
| 2015 | ASSOC | CAL | 44,059 | 0,000 | -17,382 | 191/365 | 0/0 | 0 |
| 2015 | ASSOC | ALL | 44,059 | 0,000 | -17,382 | 96/365 | 0/0 | 0 |
| 2015 | JOINT | SUPPORT | 48,628 | -1,421 | -11,386 | 357/365 | 88/72 | 3 |
| 2015 | JOINT | HALVES | 47,530 | -2,176 | -12,751 | 279/365 | 69/58 | 36 |
| 2015 | JOINT | CAL | 46,732 | -2,281 | -13,959 | 279/365 | 66/58 | 39 |
| 2015 | JOINT | ALL | 45,633 | -2,780 | -14,774 | 201/365 | 47/44 | 72 |
| 2015 | ASSOC-ROT | SUPPORT | 44,353 | -3,147 | -16,059 | 359/365 | 50/52 | 0 |
| 2015 | ASSOC-ROT | HALVES | 44,059 | 0,000 | -17,382 | 82/365 | 0/0 | 102 |
| 2015 | ASSOC-ROT | CAL | 44,353 | -3,147 | -16,059 | 294/365 | 50/52 | 0 |
| 2015 | ASSOC-ROT | ALL | 44,059 | 0,000 | -17,382 | 82/365 | 0/0 | 102 |
| 2015 | ASSOC-LAG7 | SUPPORT | 44,059 | 0,000 | -17,382 | 359/365 | 0/0 | 4 |
| 2015 | ASSOC-LAG7 | HALVES | 44,059 | 0,000 | -17,382 | 359/365 | 0/0 | 4 |
| 2015 | ASSOC-LAG7 | CAL | 44,059 | 0,000 | -17,382 | 195/365 | 0/0 | 4 |
| 2015 | ASSOC-LAG7 | ALL | 44,059 | 0,000 | -17,382 | 195/365 | 0/0 | 4 |
| 2016 | ASSOC | SUPPORT | 46,932 | 0,000 | -13,006 | 360/366 | 0/0 | 0 |
| 2016 | ASSOC | HALVES | 46,932 | 0,000 | -13,006 | 158/366 | 0/0 | 0 |
| 2016 | ASSOC | CAL | 46,932 | 0,000 | -13,006 | 92/366 | 0/0 | 0 |
| 2016 | ASSOC | ALL | 46,932 | 0,000 | -13,006 | 92/366 | 0/0 | 0 |
| 2016 | JOINT | SUPPORT | 47,995 | -3,091 | -11,438 | 360/366 | 69/77 | 2 |
| 2016 | JOINT | HALVES | 47,995 | -3,091 | -11,438 | 275/366 | 69/77 | 2 |
| 2016 | JOINT | CAL | 46,337 | -4,600 | -13,649 | 158/366 | 46/53 | 49 |
| 2016 | JOINT | ALL | 46,337 | -4,600 | -13,649 | 158/366 | 46/53 | 49 |
| 2016 | ASSOC-ROT | SUPPORT | 50,403 | -0,293 | -10,114 | 360/366 | 45/46 | 0 |
| 2016 | ASSOC-ROT | HALVES | 46,932 | 0,000 | -13,006 | 273/366 | 0/0 | 91 |
| 2016 | ASSOC-ROT | CAL | 50,403 | -0,293 | -10,114 | 91/366 | 45/46 | 0 |
| 2016 | ASSOC-ROT | ALL | 46,932 | 0,000 | -13,006 | 0/366 | 0/0 | 91 |
| 2016 | ASSOC-LAG7 | SUPPORT | 46,932 | 0,000 | -13,006 | 360/366 | 0/0 | 0 |
| 2016 | ASSOC-LAG7 | HALVES | 46,932 | 0,000 | -13,006 | 360/366 | 0/0 | 0 |
| 2016 | ASSOC-LAG7 | CAL | 46,932 | 0,000 | -13,006 | 0/366 | 0/0 | 0 |
| 2016 | ASSOC-LAG7 | ALL | 46,932 | 0,000 | -13,006 | 0/366 | 0/0 | 0 |
| 2017 | ASSOC | SUPPORT | 51,221 | -6,835 | -3,935 | 360/365 | 74/90 | 0 |
| 2017 | ASSOC | HALVES | 53,403 | 0,000 | -1,412 | 87/365 | 0/0 | 164 |
| 2017 | ASSOC | CAL | 51,221 | -6,835 | -3,935 | 251/365 | 74/90 | 0 |
| 2017 | ASSOC | ALL | 53,403 | 0,000 | -1,412 | 87/365 | 0/0 | 164 |
| 2017 | JOINT | SUPPORT | 52,771 | -5,648 | -1,491 | 360/365 | 80/93 | 3 |
| 2017 | JOINT | HALVES | 52,693 | -5,183 | -1,274 | 202/365 | 65/83 | 28 |
| 2017 | JOINT | CAL | 53,956 | -3,321 | -0,000 | 224/365 | 61/60 | 55 |
| 2017 | JOINT | ALL | 54,001 | -3,446 | -0,362 | 147/365 | 45/48 | 83 |
| 2017 | ASSOC-ROT | SUPPORT | 50,206 | -8,468 | -3,448 | 360/365 | 73/99 | 0 |
| 2017 | ASSOC-ROT | HALVES | 53,403 | 0,000 | -1,412 | 0/365 | 0/0 | 172 |
| 2017 | ASSOC-ROT | CAL | 50,206 | -8,468 | -3,448 | 360/365 | 73/99 | 0 |
| 2017 | ASSOC-ROT | ALL | 53,403 | 0,000 | -1,412 | 0/365 | 0/0 | 172 |
| 2017 | ASSOC-LAG7 | SUPPORT | 46,122 | -12,091 | -9,450 | 360/365 | 78/111 | 0 |
| 2017 | ASSOC-LAG7 | HALVES | 53,403 | 0,000 | -1,412 | 0/365 | 0/0 | 189 |
| 2017 | ASSOC-LAG7 | CAL | 51,003 | -5,636 | -4,546 | 114/365 | 42/72 | 75 |
| 2017 | ASSOC-LAG7 | ALL | 53,403 | 0,000 | -1,412 | 0/365 | 0/0 | 189 |
| 2018 | ASSOC | SUPPORT | 51,599 | -8,193 | -4,062 | 364/365 | 72/87 | 1 |
| 2018 | ASSOC | HALVES | 55,352 | -0,833 | +0,570 | 1/365 | 0/1 | 159 |
| 2018 | ASSOC | CAL | 51,599 | -8,193 | -4,062 | 159/365 | 72/87 | 1 |
| 2018 | ASSOC | ALL | 55,632 | 0,000 | +0,961 | 0/365 | 0/0 | 160 |
| 2018 | JOINT | SUPPORT | 53,687 | -4,684 | -1,647 | 364/365 | 39/46 | 0 |
| 2018 | JOINT | HALVES | 53,687 | -4,684 | -1,647 | 205/365 | 39/46 | 0 |
| 2018 | JOINT | CAL | 53,687 | -4,684 | -1,647 | 231/365 | 39/46 | 0 |
| 2018 | JOINT | ALL | 53,687 | -4,684 | -1,647 | 159/365 | 39/46 | 0 |
| 2018 | ASSOC-ROT | SUPPORT | 55,073 | -6,330 | -1,923 | 364/365 | 82/84 | 0 |
| 2018 | ASSOC-ROT | HALVES | 55,738 | -3,311 | +0,398 | 84/365 | 43/41 | 82 |
| 2018 | ASSOC-ROT | CAL | 55,073 | -6,330 | -1,923 | 167/365 | 82/84 | 0 |
| 2018 | ASSOC-ROT | ALL | 55,738 | -3,311 | +0,398 | 84/365 | 43/41 | 82 |
| 2018 | ASSOC-LAG7 | SUPPORT | 46,345 | -14,009 | -9,110 | 364/365 | 74/108 | 0 |
| 2018 | ASSOC-LAG7 | HALVES | 55,632 | 0,000 | +0,961 | 0/365 | 0/0 | 182 |
| 2018 | ASSOC-LAG7 | CAL | 52,289 | -6,483 | -2,503 | 94/365 | 40/54 | 88 |
| 2018 | ASSOC-LAG7 | ALL | 55,632 | 0,000 | +0,961 | 0/365 | 0/0 | 182 |
| 2019 | ASSOC | SUPPORT | 53,980 | -1,099 | -3,311 | 362/365 | 93/75 | 3 |
| 2019 | ASSOC | HALVES | 48,995 | 0,000 | -7,324 | 96/365 | 0/0 | 171 |
| 2019 | ASSOC | CAL | 53,980 | -1,099 | -3,311 | 266/365 | 93/75 | 3 |
| 2019 | ASSOC | ALL | 48,995 | 0,000 | -7,324 | 0/365 | 0/0 | 171 |
| 2019 | JOINT | SUPPORT | 53,764 | -3,411 | -2,432 | 362/365 | 141/124 | 3 |
| 2019 | JOINT | HALVES | 48,778 | -5,676 | -7,143 | 194/365 | 48/49 | 171 |
| 2019 | JOINT | CAL | 54,892 | -1,497 | -1,591 | 274/365 | 124/104 | 40 |
| 2019 | JOINT | ALL | 48,778 | -5,676 | -7,143 | 143/365 | 48/49 | 171 |
| 2019 | ASSOC-ROT | SUPPORT | 50,822 | -2,509 | -4,532 | 362/365 | 93/87 | 0 |
| 2019 | ASSOC-ROT | HALVES | 46,813 | -4,737 | -8,832 | 199/365 | 45/56 | 79 |
| 2019 | ASSOC-ROT | CAL | 50,822 | -2,509 | -4,532 | 281/365 | 93/87 | 0 |
| 2019 | ASSOC-ROT | ALL | 46,813 | -4,737 | -8,832 | 199/365 | 45/56 | 79 |
| 2019 | ASSOC-LAG7 | SUPPORT | 47,781 | -7,173 | -7,117 | 362/365 | 87/92 | 3 |
| 2019 | ASSOC-LAG7 | HALVES | 49,294 | -0,017 | -6,996 | 100/365 | 2/1 | 179 |
| 2019 | ASSOC-LAG7 | CAL | 47,781 | -7,173 | -7,117 | 276/365 | 87/92 | 3 |
| 2019 | ASSOC-LAG7 | ALL | 48,995 | 0,000 | -7,324 | 97/365 | 0/0 | 182 |
| 2020–21 | ASSOC | SUPPORT | 49,297 | -13,427 | -7,959 | 722/731 | 168/224 | 0 |
| 2020–21 | ASSOC | HALVES | 52,857 | -7,346 | -3,062 | 361/731 | 98/112 | 182 |
| 2020–21 | ASSOC | CAL | 49,297 | -13,427 | -7,959 | 731/731 | 168/224 | 0 |
| 2020–21 | ASSOC | ALL | 52,857 | -7,346 | -3,062 | 361/731 | 98/112 | 182 |
| 2020–21 | JOINT | SUPPORT | 54,233 | -6,962 | -2,429 | 722/731 | 105/126 | 3 |
| 2020–21 | JOINT | HALVES | 54,233 | -6,962 | -2,429 | 560/731 | 105/126 | 3 |
| 2020–21 | JOINT | CAL | 54,233 | -6,962 | -2,429 | 565/731 | 105/126 | 3 |
| 2020–21 | JOINT | ALL | 54,233 | -6,962 | -2,429 | 475/731 | 105/126 | 3 |
| 2020–21 | ASSOC-ROT | SUPPORT | 52,965 | -8,151 | -3,344 | 722/731 | 168/203 | 9 |
| 2020–21 | ASSOC-ROT | HALVES | 52,965 | -8,151 | -3,344 | 371/731 | 168/203 | 9 |
| 2020–21 | ASSOC-ROT | CAL | 54,197 | -5,995 | -1,634 | 333/731 | 81/122 | 177 |
| 2020–21 | ASSOC-ROT | ALL | 54,197 | -5,995 | -1,634 | 203/731 | 81/122 | 177 |
| 2020–21 | ASSOC-LAG7 | SUPPORT | 54,010 | -5,552 | -2,245 | 722/731 | 58/96 | 0 |
| 2020–21 | ASSOC-LAG7 | HALVES | 57,362 | 0,000 | +1,056 | 9/731 | 0/0 | 154 |
| 2020–21 | ASSOC-LAG7 | CAL | 54,010 | -5,552 | -2,245 | 530/731 | 58/96 | 0 |
| 2020–21 | ASSOC-LAG7 | ALL | 57,362 | 0,000 | +1,056 | 0/731 | 0/0 | 154 |
