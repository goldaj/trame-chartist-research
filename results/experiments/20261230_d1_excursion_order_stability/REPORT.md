# Excursions contiguës J+1 : stabilité des décisions

**Conclusion : aucune promotion.** Les cellules ORDER dont le sens paraît stable dans TRAIN et CAL ne transportent pas leur bénéfice de 2019 vers 2020–21. Le protocole est [préenregistré](PREREGISTRATION.md). Réserve 2022–2026 fermée.

## Méthode et contrôles
Même série BTC Bitstamp et mêmes six fenêtres que le parent. 72/72 BA du parent identiques; 96 nouvelles évaluations (4 variantes × 4 masques × 6 origines). Les masques ne changent que les décisions d'une cellule rejetée vers LAST, ajusté sur TRAIN. CAL n'entraîne pas une nouvelle table prédictive; ses classes déjà connues servent au masque. HALVES impose accord du sens ajusté dans les deux moitiés TRAIN, CAL l'accord du sens ajusté dans CAL, SUPPORT cinq observations de chacune des classes en CAL; ALL leur intersection. Les quatre masques exigent le support TRAIN initial. Un accord sans support CAL reste un accord de sens, et non une validation de support. Le sens calculé dans une cellule vide est celui du lissage de fréquence par classe, mais ALL et SUPPORT l'écartent. Aucune taille ou origine choisie à partir du test.

6561 fixtures exhaustives sur les excursions, 116 préfixes, recomposition par cellule et vérification des sous-ensembles de flips. Deux exécutions identiques : 12.577 et 12.895 s, FNV-1a 64 du JSON compact df57155d084a385. Les résultats sont agrégés, sans série brute ni décisions datées. Exécution Node : `node backtest.js <fichier CSV tronqué à 2021>` (empreinte contrôlée).

## Résultats
BA en %, bornes unilatérales 95% de la différence en points, R = réparations, D = dommages contre LAST. LAST est la table ajustée, pas le signe brut.

| Origine | Variante | Masque | BA | b LAST | b COUNT8 | Soutien du masque | R/D |
|---|---|---|---:|---:|---:|---:|---:|
| 2015 | ORDER | SUPPORT | 46,748 | -0,056 | -13,791 | 363/365 | 34/26 |
| 2015 | ORDER | HALVES | 44,075 | -0,045 | -17,402 | 128/365 | 1/1 |
| 2015 | ORDER | CAL | 46,748 | -0,056 | -13,791 | 251/365 | 34/26 |
| 2015 | ORDER | ALL | 44,059 | 0,000 | -17,382 | 126/365 | 0/0 |
| 2015 | EXC-ORDER | SUPPORT | 53,181 | 4,089 | -6,128 | 300/365 | 69/37 |
| 2015 | EXC-ORDER | HALVES | 51,387 | 2,098 | -8,390 | 185/365 | 57/31 |
| 2015 | EXC-ORDER | CAL | 46,998 | -0,043 | -13,091 | 145/365 | 33/24 |
| 2015 | EXC-ORDER | ALL | 45,187 | -1,682 | -14,886 | 100/365 | 20/17 |
| 2015 | ORDER-REV | SUPPORT | 50,120 | 3,030 | -9,772 | 363/365 | 61/42 |
| 2015 | ORDER-REV | HALVES | 50,137 | 3,063 | -9,767 | 262/365 | 62/43 |
| 2015 | ORDER-REV | CAL | 50,120 | 3,030 | -9,772 | 260/365 | 61/42 |
| 2015 | ORDER-REV | ALL | 50,120 | 3,030 | -9,772 | 260/365 | 61/42 |
| 2015 | ORDER-LAG7 | SUPPORT | 49,941 | -1,215 | -11,697 | 363/365 | 98/77 |
| 2015 | ORDER-LAG7 | HALVES | 44,059 | 0,000 | -17,382 | 188/365 | 0/0 |
| 2015 | ORDER-LAG7 | CAL | 47,312 | -0,270 | -13,235 | 188/365 | 52/43 |
| 2015 | ORDER-LAG7 | ALL | 44,059 | 0,000 | -17,382 | 93/365 | 0/0 |
| 2016 | ORDER | SUPPORT | 45,952 | -7,721 | -14,214 | 363/366 | 80/81 |
| 2016 | ORDER | HALVES | 46,071 | -5,385 | -12,369 | 276/366 | 30/44 |
| 2016 | ORDER | CAL | 46,593 | -7,040 | -13,636 | 163/366 | 82/81 |
| 2016 | ORDER | ALL | 45,430 | -5,958 | -12,987 | 72/366 | 28/44 |
| 2016 | EXC-ORDER | SUPPORT | 49,368 | -2,217 | -9,747 | 363/366 | 89/94 |
| 2016 | EXC-ORDER | HALVES | 49,927 | -0,094 | -8,871 | 192/366 | 45/48 |
| 2016 | EXC-ORDER | CAL | 50,064 | -0,962 | -9,406 | 294/366 | 83/83 |
| 2016 | EXC-ORDER | ALL | 49,286 | -0,759 | -9,398 | 161/366 | 43/48 |
| 2016 | ORDER-REV | SUPPORT | 49,167 | -3,288 | -11,395 | 363/366 | 94/86 |
| 2016 | ORDER-REV | HALVES | 49,606 | -0,618 | -11,434 | 275/366 | 44/48 |
| 2016 | ORDER-REV | CAL | 49,808 | -2,679 | -10,819 | 300/366 | 96/86 |
| 2016 | ORDER-REV | ALL | 48,965 | -1,222 | -11,987 | 208/366 | 42/48 |
| 2016 | ORDER-LAG7 | SUPPORT | 46,932 | 0,000 | -13,006 | 363/366 | 0/0 |
| 2016 | ORDER-LAG7 | HALVES | 46,932 | 0,000 | -13,006 | 244/366 | 0/0 |
| 2016 | ORDER-LAG7 | CAL | 46,932 | 0,000 | -13,006 | 0/366 | 0/0 |
| 2016 | ORDER-LAG7 | ALL | 46,932 | 0,000 | -13,006 | 0/366 | 0/0 |
| 2017 | ORDER | SUPPORT | 52,591 | -4,338 | -2,986 | 363/365 | 67/64 |
| 2017 | ORDER | HALVES | 52,111 | -3,548 | -3,144 | 117/365 | 18/32 |
| 2017 | ORDER | CAL | 54,558 | -1,014 | -0,333 | 83/365 | 51/32 |
| 2017 | ORDER | ALL | 53,403 | 0,000 | -1,412 | 0/365 | 0/0 |
| 2017 | EXC-ORDER | SUPPORT | 51,621 | -5,975 | -3,631 | 352/365 | 82/93 |
| 2017 | EXC-ORDER | HALVES | 52,096 | -3,480 | -2,884 | 225/365 | 33/48 |
| 2017 | EXC-ORDER | CAL | 53,263 | -2,397 | -2,017 | 71/365 | 31/40 |
| 2017 | EXC-ORDER | ALL | 52,634 | -2,938 | -2,754 | 54/365 | 23/31 |
| 2017 | ORDER-REV | SUPPORT | 52,159 | -6,135 | -2,113 | 363/365 | 90/94 |
| 2017 | ORDER-REV | HALVES | 52,893 | -3,363 | -0,694 | 91/365 | 36/55 |
| 2017 | ORDER-REV | CAL | 52,835 | -5,187 | -1,142 | 186/365 | 92/94 |
| 2017 | ORDER-REV | ALL | 52,893 | -3,363 | -0,694 | 91/365 | 36/55 |
| 2017 | ORDER-LAG7 | SUPPORT | 54,736 | -3,454 | 0,244 | 363/365 | 84/95 |
| 2017 | ORDER-LAG7 | HALVES | 51,962 | -4,238 | -1,733 | 48/365 | 26/22 |
| 2017 | ORDER-LAG7 | CAL | 54,736 | -3,454 | 0,244 | 263/365 | 84/95 |
| 2017 | ORDER-LAG7 | ALL | 51,962 | -4,238 | -1,733 | 48/365 | 26/22 |
| 2018 | ORDER | SUPPORT | 49,586 | -9,895 | -6,125 | 365/365 | 71/94 |
| 2018 | ORDER | HALVES | 55,632 | 0,000 | 0,961 | 200/365 | 0/0 |
| 2018 | ORDER | CAL | 49,586 | -9,895 | -6,125 | 292/365 | 71/94 |
| 2018 | ORDER | ALL | 55,632 | 0,000 | 0,961 | 127/365 | 0/0 |
| 2018 | EXC-ORDER | SUPPORT | 54,430 | -5,998 | -0,863 | 325/365 | 60/64 |
| 2018 | EXC-ORDER | HALVES | 54,735 | -2,926 | 0,191 | 222/365 | 17/21 |
| 2018 | EXC-ORDER | CAL | 53,540 | -6,309 | -1,665 | 264/365 | 65/72 |
| 2018 | EXC-ORDER | ALL | 54,735 | -2,926 | 0,191 | 121/365 | 17/21 |
| 2018 | ORDER-REV | SUPPORT | 50,946 | -10,404 | -5,226 | 365/365 | 74/91 |
| 2018 | ORDER-REV | HALVES | 54,408 | -4,265 | 0,287 | 180/365 | 37/43 |
| 2018 | ORDER-REV | CAL | 50,946 | -10,404 | -5,226 | 165/365 | 74/91 |
| 2018 | ORDER-REV | ALL | 54,408 | -4,265 | 0,287 | 80/365 | 37/43 |
| 2018 | ORDER-LAG7 | SUPPORT | 48,300 | -12,022 | -6,826 | 365/365 | 69/96 |
| 2018 | ORDER-LAG7 | HALVES | 50,344 | -8,297 | -4,541 | 89/365 | 34/55 |
| 2018 | ORDER-LAG7 | CAL | 48,300 | -12,022 | -6,826 | 256/365 | 69/96 |
| 2018 | ORDER-LAG7 | ALL | 50,344 | -8,297 | -4,541 | 89/365 | 34/55 |
| 2019 | ORDER | SUPPORT | 56,010 | 2,480 | 0,915 | 364/365 | 100/73 |
| 2019 | ORDER | HALVES | 56,293 | 2,735 | 1,045 | 241/365 | 101/73 |
| 2019 | ORDER | CAL | 56,010 | 2,480 | 0,915 | 173/365 | 100/73 |
| 2019 | ORDER | ALL | 56,010 | 2,480 | 0,915 | 173/365 | 100/73 |
| 2019 | EXC-ORDER | SUPPORT | 53,929 | -0,036 | -0,060 | 364/365 | 108/91 |
| 2019 | EXC-ORDER | HALVES | 56,006 | 2,329 | 0,996 | 302/365 | 103/79 |
| 2019 | EXC-ORDER | CAL | 53,929 | -0,036 | -0,060 | 251/365 | 108/91 |
| 2019 | EXC-ORDER | ALL | 55,723 | 2,106 | 0,836 | 233/365 | 102/79 |
| 2019 | ORDER-REV | SUPPORT | 53,432 | -1,113 | -1,424 | 364/365 | 103/87 |
| 2019 | ORDER-REV | HALVES | 50,087 | -3,000 | -5,662 | 188/365 | 50/49 |
| 2019 | ORDER-REV | CAL | 53,432 | -1,113 | -1,424 | 190/365 | 103/87 |
| 2019 | ORDER-REV | ALL | 49,805 | -3,361 | -5,902 | 98/365 | 49/49 |
| 2019 | ORDER-LAG7 | SUPPORT | 54,877 | 0,931 | 0,927 | 364/365 | 103/82 |
| 2019 | ORDER-LAG7 | HALVES | 54,757 | 2,158 | -0,500 | 187/365 | 59/41 |
| 2019 | ORDER-LAG7 | CAL | 54,877 | 0,931 | 0,927 | 185/365 | 103/82 |
| 2019 | ORDER-LAG7 | ALL | 54,757 | 2,158 | -0,500 | 100/365 | 59/41 |
| 2020–21 | ORDER | SUPPORT | 50,782 | -11,382 | -6,580 | 727/731 | 186/221 |
| 2020–21 | ORDER | HALVES | 55,395 | -4,370 | -1,212 | 337/731 | 53/79 |
| 2020–21 | ORDER | CAL | 50,782 | -11,382 | -6,580 | 731/731 | 186/221 |
| 2020–21 | ORDER | ALL | 55,395 | -4,370 | -1,212 | 333/731 | 53/79 |
| 2020–21 | EXC-ORDER | SUPPORT | 50,771 | -11,030 | -5,537 | 712/731 | 133/180 |
| 2020–21 | EXC-ORDER | HALVES | 53,522 | -7,166 | -2,700 | 454/731 | 91/112 |
| 2020–21 | EXC-ORDER | CAL | 53,017 | -7,936 | -3,343 | 510/731 | 96/122 |
| 2020–21 | EXC-ORDER | ALL | 53,522 | -7,166 | -2,700 | 421/731 | 91/112 |
| 2020–21 | ORDER-REV | SUPPORT | 49,327 | -12,033 | -7,119 | 727/731 | 134/188 |
| 2020–21 | ORDER-REV | HALVES | 52,749 | -7,842 | -3,159 | 398/731 | 84/101 |
| 2020–21 | ORDER-REV | CAL | 49,327 | -12,033 | -7,119 | 731/731 | 134/188 |
| 2020–21 | ORDER-REV | ALL | 52,749 | -7,842 | -3,159 | 394/731 | 84/101 |
| 2020–21 | ORDER-LAG7 | SUPPORT | 54,628 | -5,255 | -1,294 | 727/731 | 87/91 |
| 2020–21 | ORDER-LAG7 | HALVES | 57,362 | 0,000 | 1,056 | 357/731 | 0/0 |
| 2020–21 | ORDER-LAG7 | CAL | 54,628 | -5,255 | -1,294 | 727/731 | 87/91 |
| 2020–21 | ORDER-LAG7 | ALL | 57,362 | 0,000 | 1,056 | 357/731 | 0/0 |

## Diagnostic

- 2019 : ORDER 56,293 % contre LAST 48,995 et COUNT8 50,239; ALL conserve 173/365 dates soutenues, 100 R/73 D, BA 56,010 %, b +2,480 et +0,915 pp. Les cellules 0 et 4 sont à l'origine de presque tout le gain de l'ORDER brut : 66 R classe 1 et 44 D classe 0 (+5,124 pp), puis 34 R classe 0 et 29 D classe 1 (+1,892 pp). La cellule 7 (+0,283 pp) est sans support CAL.
- 2020–21 : ORDER brut 50,782 % contre LAST 57,362. La cellule 6 passe CAL mais pas l'accord des moitiés TRAIN : 133 R classe 1 et 142 D classe 0 (−4,613 pp). ALL la filtre; reste la cellule 2, pourtant stable selon les trois masques : 53 R classe 0 et 79 D classe 1 (−1,967 pp). BA 55,395 %, b −4,370 LAST et −1,212 COUNT8. Les cellules modifiant LAST ne sont pas les mêmes : 0/4/7 en 2019, 2/6 dans la fenêtre récente. L'accord TRAIN/CAL ne garantit donc pas un signe favorable du gain sur LAST au test.
- JOINT ALL 55,723 % en 2019, puis 53,522 % en 2020–21; deux cellules stables 26 et 6 retirent respectivement 2,268 et 1,572 pp à LAST dans cette dernière fenêtre. L'amélioration du filtre par rapport au parent faible ne signifie pas amélioration sur LAST.
- 16/96 ont une borne positive contre LAST, 8/96 contre LAST **et** COUNT8, tous en 2019 dont deux variantes retardées témoins. 0/96 dominent également BAG et les témoins REV/LAG par les bornes, 12/96 reproduisent exactement LAST, 0/96 atteignent 60 %. Maximum 57,362 % (réplique LAST). Les mêmes règles sont négatives ou neutres en 2020–21. Les lectures des cellules après coup sont des diagnostics; aucune correction a posteriori.

**Décision :** fermer cette ablation de l'ordre contigu en J+1 sans réoptimiser les masques. Tester de nouveaux mécanismes plutôt que multiplier les seuils sur ce résultat.
