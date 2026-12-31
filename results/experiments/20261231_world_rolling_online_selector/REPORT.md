# WORLD — choisir l'expert à chaque bougie à partir des réponses déjà connues

**Non promu.** L'idée d'un changement d'algorithme permis à chaque token est testée ici sur les quatre experts préquentiels du parent, sans chercher sur DEV les durées les plus favorables. Trois durées et deux marges fixées avant calcul ([protocole](PROTOCOL.md)).

## Contrôle
BTC/ETH/XRP/LTC, 16 SHA Bitstamp déjà admis ; 148 points TRAIN, 332 TRAIN+CAL puis 1 096 origines DEV continues par actif. 96/96 scores du [parent](../20261231_world_projection_prequential_isolation/REPORT.md) exactement reproduits. 175 géométries, 6 561 mots, 188 contrôles de caractéristiques par préfixe, 4 égalités initiales et perturbations de première réponse du parent ; 120 contrôles supplémentaires de préfixe et 120 perturbations de réponse courante (6 politiques ×4 actifs ×5 longueurs), aucun accès au label à prédire. Deux reprises 5,209 et 5,269 s identiques ; SHA-256 du résultat local a.json `8e5133998c01f2207ad0759ea64dc304d8d78d8b6ba4157d8bfec0cb9d348b59`. [Scores agrégés](scores.json) sérialisés pour publication, aucun prix/trajectoire ni réserve.

À chaque étape, la BA récente sur les **prévisions qui ont réellement été produites** départage quatre experts, non celles refaites par le modèle présent ; changement permis chaque jour, et uniquement après observation du résultat précédent. Sélecteur initial LAST, historique incomplet et classe rare repli LAST. Durée en jours de réponses effectivement notées, marge en points de BA.

| Actif / période | Durée-marge | BA % | Borne absolue % | Borne vs LAST online pp | Borne vs COUNT online pp | R/D vs LAST | Changements d'expert | Sélections LAST/COUNT/RANK/MIGRATION |
|---|---|---:|---:|---:|---:|---:|---:|---|
| BTC 2019 | 30-0 | 49,160 | 45,198 | -4,444 | -4,712 | 16/23 | 50 | 158/54/104/49 |
| BTC 2019 | 30-2 | 48,861 | 44,301 | -4,957 | -5,318 | 14/22 | 49 | 204/28/84/49 |
| BTC 2019 | 90-0 | 49,626 | 45,488 | -3,824 | -4,276 | 17/22 | 29 | 124/63/44/134 |
| BTC 2019 | 90-2 | 51,521 | 47,140 | -0,817 | -2,184 | 15/13 | 20 | 235/9/3/118 |
| BTC 2019 | 180-0 | 50,174 | 45,758 | -2,407 | -2,962 | 14/17 | 7 | 198/0/18/149 |
| BTC 2019 | 180-2 | 50,739 | 46,464 | -1,649 | -2,286 | 11/12 | 4 | 241/0/0/124 |
| BTC 2020–21 | 30-0 | 56,985 | 53,856 | -1,294 | -2,624 | 10/13 | 42 | 381/307/1/42 |
| BTC 2020–21 | 30-2 | 57,261 | 54,096 | -0,866 | -2,388 | 10/11 | 32 | 433/255/1/42 |
| BTC 2020–21 | 90-0 | 58,336 | 55,336 | -0,086 | -1,036 | 16/10 | 13 | 249/430/0/52 |
| BTC 2020–21 | 90-2 | 58,012 | 55,025 | -0,231 | -1,500 | 10/6 | 17 | 453/278/0/0 |
| BTC 2020–21 | 180-0 | 58,738 | 55,636 | 0,452 | -0,469 | 17/8 | 5 | 317/413/0/1 |
| BTC 2020–21 | 180-2 | 58,012 | 54,862 | -0,142 | -1,472 | 11/7 | 7 | 433/298/0/0 |
| ETH 2019 | 30-0 | 55,187 | 52,053 | -3,008 | -1,448 | 9/14 | 46 | 216/39/61/49 |
| ETH 2019 | 30-2 | 55,471 | 52,263 | -2,735 | -1,247 | 9/13 | 32 | 267/26/44/28 |
| ETH 2019 | 90-0 | 56,304 | 53,422 | -1,587 | 0,032 | 4/5 | 15 | 235/5/120/5 |
| ETH 2019 | 90-2 | 56,530 | 52,905 | -0,175 | 0,149 | 2/2 | 6 | 278/0/87/0 |
| ETH 2019 | 180-0 | 56,833 | 53,990 | -0,543 | 0,575 | 4/3 | 5 | 256/0/109/0 |
| ETH 2019 | 180-2 | 56,510 | 52,893 | 0,000 | 0,212 | 0/0 | 5 | 357/0/8/0 |
| ETH 2020–21 | 30-0 | 55,147 | 52,755 | -1,403 | -3,805 | 32/31 | 82 | 172/384/99/76 |
| ETH 2020–21 | 30-2 | 54,691 | 52,186 | -1,835 | -4,185 | 27/29 | 85 | 211/357/96/67 |
| ETH 2020–21 | 90-0 | 54,525 | 51,571 | -2,883 | -4,489 | 34/38 | 65 | 99/410/162/60 |
| ETH 2020–21 | 90-2 | 56,003 | 53,091 | -1,016 | -3,160 | 28/21 | 38 | 331/308/86/6 |
| ETH 2020–21 | 180-0 | 56,653 | 54,083 | -0,316 | -2,058 | 43/31 | 24 | 57/427/246/1 |
| ETH 2020–21 | 180-2 | 57,040 | 54,696 | 0,219 | -1,477 | 33/19 | 15 | 364/303/64/0 |
| XRP 2019 | 30-0 | 57,285 | 53,716 | -2,698 | -2,054 | 14/16 | 16 | 239/122/4/0 |
| XRP 2019 | 30-2 | 57,360 | 53,298 | -2,826 | -1,863 | 11/13 | 18 | 257/108/0/0 |
| XRP 2019 | 90-0 | 57,217 | 53,828 | -2,812 | -2,309 | 5/8 | 14 | 298/67/0/0 |
| XRP 2019 | 90-2 | 57,843 | 54,301 | -1,694 | -2,144 | 3/4 | 4 | 331/34/0/0 |
| XRP 2019 | 180-0 | 58,394 | 55,159 | -0,314 | -1,627 | 3/2 | 9 | 337/28/0/0 |
| XRP 2019 | 180-2 | 58,100 | 54,790 | 0,000 | -2,400 | 0/0 | 2 | 364/1/0/0 |
| XRP 2020–21 | 30-0 | 55,891 | 52,917 | -2,194 | -2,146 | 17/23 | 45 | 398/246/87/0 |
| XRP 2020–21 | 30-2 | 55,601 | 52,668 | -2,361 | -2,493 | 14/22 | 47 | 450/199/82/0 |
| XRP 2020–21 | 90-0 | 55,839 | 53,083 | -2,063 | -2,291 | 19/26 | 30 | 307/258/166/0 |
| XRP 2020–21 | 90-2 | 55,891 | 52,962 | -1,681 | -2,607 | 9/15 | 29 | 507/131/93/0 |
| XRP 2020–21 | 180-0 | 56,082 | 53,032 | -2,165 | -1,833 | 26/31 | 43 | 243/296/192/0 |
| XRP 2020–21 | 180-2 | 56,005 | 52,725 | -1,364 | -2,535 | 2/7 | 22 | 673/58/0/0 |
| LTC 2019 | 30-0 | 52,628 | 49,849 | -3,571 | -2,888 | 28/32 | 40 | 144/64/69/88 |
| LTC 2019 | 30-2 | 52,913 | 50,098 | -2,992 | -2,613 | 27/30 | 30 | 158/58/68/81 |
| LTC 2019 | 90-0 | 51,524 | 48,484 | -4,112 | -3,157 | 25/33 | 28 | 160/37/61/107 |
| LTC 2019 | 90-2 | 51,276 | 47,760 | -3,938 | -3,626 | 9/18 | 31 | 264/2/26/73 |
| LTC 2019 | 180-0 | 52,357 | 49,354 | -2,714 | -2,795 | 10/15 | 12 | 246/18/15/86 |
| LTC 2019 | 180-2 | 51,794 | 47,752 | -4,105 | -3,686 | 0/7 | 16 | 344/0/0/21 |
| LTC 2020–21 | 30-0 | 51,614 | 48,676 | -3,504 | -3,112 | 43/55 | 98 | 235/187/177/132 |
| LTC 2020–21 | 30-2 | 52,018 | 49,074 | -2,872 | -2,628 | 40/49 | 83 | 298/155/168/110 |
| LTC 2020–21 | 90-0 | 51,043 | 47,893 | -4,101 | -3,852 | 49/66 | 75 | 207/173/151/200 |
| LTC 2020–21 | 90-2 | 51,966 | 48,999 | -2,643 | -2,517 | 31/41 | 62 | 471/57/62/141 |
| LTC 2020–21 | 180-0 | 51,898 | 48,753 | -2,943 | -3,035 | 40/51 | 42 | 376/93/51/211 |
| LTC 2020–21 | 180-2 | 52,690 | 49,609 | -1,585 | -1,931 | 24/29 | 17 | 590/1/0/140 |

## Conclusion
- Meilleur **BTC 2020–21 SELECT-180-0 58,738 %** contre LAST online 57,362 %, COUNT online 58,637 % et COUNT étendu figé 59,011 %. +1,376 point vs LAST, borne +0,452, mais +0,101 seulement vs COUNT online, borne −0,469 ; vs COUNT figé −0,273 point, borne −0,987. Le score absolu inférieur 55,636 %. 25 décisions réellement changées (17 réparations/8 dégradations ; classe0 14/4, classe1 3/4), 5 changements d'expert à l'intérieur de cette fenêtre, 413 sélections COUNT sur731. **En 2019**, la même règle 50,174 % contre LAST 51,005 %. Aucun transport.
- ETH récent SELECT-180-2 57,040 % et borne +0,219 point vs LAST, mais −1,477 vs COUNT online. 2/48 bornes positives LAST, 4 COUNT, **0 conjointes**, 2 alias exacts LAST, 0 scores à 60 %. Les fenêtres plus courtes ne trouvent pas une correction mieux transportée dans ce panel. Un changement d'expert n'implique pas que la décision change.
- Ce sont des comparaisons descriptives sur anciennes fenêtres ouvertes, non tests indépendants de tous les réglages imaginables ni signaux exploitables en production. La conclusion ne porte que sur cette sélection selon performance réalisée passée. Garder la possibilité de changements à chaque token, mais tester une détection ex ante des erreurs complémentaires, non une sur-optimisation de la durée.
 
**144 évaluations/rejeux (96 parent, 48 nouvelles politiques), zéro nouvel alphabet.**
