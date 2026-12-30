# Grammaire des composantes connexes d'intervalles J+1

## Résultat

**Négatif ; aucune promotion.** Les huit ranges complets ont une seule composante connexe sur chaque origine des six fenêtres observées (deux clés LAST seulement). Les corps divisent effectivement l'espace visité, mais la partition reste trop pauvre pour atteindre 60 % même avec le choix rétrospectif optimal par cellule. Maximum oracle libre de ce lot : 59,270 % (témoin retardé), et 59,068 % sous support CAL. Ce plafond concerne uniquement la table fixe de cette grammaire, pas toutes les méthodes prédictives possibles.

2020–21 : COMP-JOINT = 47,830 %, contre LAST ajusté 57,362 %, 133 réparations / 212 destructions, borne appariée −13,539 points vs LAST et −8,044 vs COUNT8. 690/731 origines supportées, 10 cellules, plafond libre 57,555 %, sous support 57,362 %. Les trois bras RANGE reproduisent LAST sur cette fenêtre ; COMP-JOINT et COMP-JOINT-REV donnent exactement les mêmes décisions dans les six fenêtres, malgré leurs définitions distinctes. Les corps distinguent 246/731 clés de la grammaire range récente. Cette distinction ne fournit donc pas une information exploitable pour la décision.

66 évaluations nouvelles : 11 bornes appariées positives vs LAST, aucune simultanément vs COUNT8, aucune BA ≥60 %. Le meilleur score du lot (57,362 %) est le témoin RANGE récent qui reproduit LAST. Le support fréquent ne suffit pas : la classe réelle reste mélangée dans les cellules.

## Méthode et contrôles

[Protocole préenregistré](PROTOCOL.md), commit `a66105bf21b49a271b913ece52dfa04dff1106f6`. Données BTC/USD Bitstamp existantes 2012–2021 uniquement ; cible prochaine clôture, six découpages chronologiques, TRAIN pour LAST ajusté, CAL pour la table, support minimum cinq par classe, repli LAST. Aucun choix sur MONITOR, réserve 2022–2026 fermée. Comparaisons bootstrap circulaire blocs 30, 1 000 reprises. Aucun prix/prediction individuel publié.

Fusion par tri et balayage, intervalles fermés (le contact joint les composantes). Contrôle graphe d'intersection indépendant : 1 296 quadruplets par fenêtre ; invariance affine croissante, échange premier/dernier au renversement, cohérence des rangs. 924 contrôles de préfixe (132×5 +264). 420/420 scores du parent LZ78 identiques ; deux replays JSON exactement identiques (24.442 / 24.241 s ; FNV64 73f4cba94fededd5). Reproduction : `node run.js <CSV Bitstamp limité aux dates 2012-01-01–2021-12-31>` ; vérification FNV64 8bc16902c74ab2e0 du corpus exact. 

| MONITOR | Bras | BA % | Borne absolue % | Borne Δ LAST pt | Borne Δ COUNT8 pt | R/D | Support CAL | Cellules | Oracle libre % | Oracle supporté % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | COMP-N | 53,244 | 50,697 | 4,721 | -5,834 | 100/70 | 346/365 | 6 | 56,491 | 55,627 |
| 2015 | COMP-RANK | 51,497 | 50,240 | 3,065 | -7,762 | 109/87 | 344/365 | 6 | 56,392 | 54,098 |
| 2015 | COMP-JOINT | 51,465 | 49,056 | 3,155 | -7,430 | 88/65 | 329/365 | 10 | 56,491 | 53,848 |
| 2015 | RANGE-N | 55,941 | 51,678 | 3,356 | -4,462 | 204/161 | 365/365 | 2 | 55,941 | 55,941 |
| 2015 | RANGE-RANK | 55,941 | 51,678 | 3,356 | -4,462 | 204/161 | 365/365 | 2 | 55,941 | 55,941 |
| 2015 | RANGE-JOINT | 55,941 | 51,678 | 3,356 | -4,462 | 204/161 | 365/365 | 2 | 55,941 | 55,941 |
| 2015 | COMP-REV | 51,763 | 50,405 | 3,278 | -7,664 | 109/86 | 365/365 | 6 | 56,440 | 56,440 |
| 2015 | COMP-JOINT-REV | 51,465 | 49,056 | 3,155 | -7,430 | 88/65 | 329/365 | 10 | 56,491 | 53,848 |
| 2015 | COMP-JOINT-LAG7 | 48,857 | 45,901 | -1,673 | -11,128 | 96/82 | 321/365 | 10 | 56,906 | 56,873 |
| 2015 | COMP-JOINT-SHIFT | 46,852 | 42,526 | 1,042 | -14,883 | 19/8 | 346/365 | 10 | 56,491 | 55,627 |
| 2015 | COMP-RANK-LAG7 | 48,242 | 44,646 | -2,921 | -12,155 | 99/87 | 333/365 | 6 | 56,822 | 56,822 |
| 2016 | COMP-N | 49,368 | 44,595 | -5,410 | -11,252 | 160/156 | 352/366 | 6 | 54,139 | 53,599 |
| 2016 | COMP-RANK | 48,242 | 44,427 | -5,746 | -11,827 | 145/144 | 325/366 | 6 | 54,139 | 52,473 |
| 2016 | COMP-JOINT | 48,416 | 43,948 | -5,720 | -11,944 | 146/146 | 321/366 | 10 | 54,322 | 52,637 |
| 2016 | RANGE-N | 53,068 | 49,528 | -0,944 | -7,239 | 190/176 | 366/366 | 2 | 53,068 | 53,068 |
| 2016 | RANGE-RANK | 53,068 | 49,528 | -0,944 | -7,239 | 190/176 | 366/366 | 2 | 53,068 | 53,068 |
| 2016 | RANGE-JOINT | 53,068 | 49,528 | -0,944 | -7,239 | 190/176 | 366/366 | 2 | 53,068 | 53,068 |
| 2016 | COMP-REV | 51,401 | 47,245 | -2,958 | -9,409 | 166/159 | 325/366 | 6 | 54,139 | 52,473 |
| 2016 | COMP-JOINT-REV | 48,416 | 43,948 | -5,720 | -11,944 | 146/146 | 321/366 | 10 | 54,322 | 52,637 |
| 2016 | COMP-JOINT-LAG7 | 53,498 | 50,546 | 0,606 | -6,282 | 154/133 | 314/366 | 10 | 55,147 | 53,498 |
| 2016 | COMP-JOINT-SHIFT | 48,315 | 45,770 | -2,838 | -10,975 | 68/48 | 321/366 | 10 | 54,322 | 52,637 |
| 2016 | COMP-RANK-LAG7 | 52,244 | 49,596 | 0,003 | -7,181 | 142/128 | 325/366 | 6 | 55,147 | 53,810 |
| 2017 | COMP-N | 49,489 | 46,575 | -8,836 | -5,614 | 118/121 | 365/365 | 6 | 54,769 | 54,769 |
| 2017 | COMP-RANK | 49,489 | 46,575 | -8,836 | -5,614 | 118/121 | 365/365 | 6 | 53,940 | 53,940 |
| 2017 | COMP-JOINT | 51,364 | 47,862 | -6,372 | -3,648 | 86/79 | 304/365 | 10 | 55,536 | 54,400 |
| 2017 | RANGE-N | 46,597 | 43,831 | -12,337 | -7,243 | 164/201 | 365/365 | 2 | 53,403 | 53,403 |
| 2017 | RANGE-RANK | 46,597 | 43,831 | -12,337 | -7,243 | 164/201 | 365/365 | 2 | 53,403 | 53,403 |
| 2017 | RANGE-JOINT | 46,597 | 43,831 | -12,337 | -7,243 | 164/201 | 365/365 | 2 | 53,403 | 53,403 |
| 2017 | COMP-REV | 49,152 | 46,277 | -8,966 | -5,892 | 117/121 | 365/365 | 6 | 53,940 | 53,940 |
| 2017 | COMP-JOINT-REV | 51,364 | 47,862 | -6,372 | -3,648 | 86/79 | 304/365 | 11 | 55,874 | 54,400 |
| 2017 | COMP-JOINT-LAG7 | 48,504 | 45,221 | -9,451 | -4,737 | 113/131 | 297/365 | 10 | 57,750 | 53,618 |
| 2017 | COMP-JOINT-SHIFT | 48,884 | 44,642 | -9,145 | -5,503 | 58/93 | 291/365 | 10 | 55,536 | 54,400 |
| 2017 | COMP-RANK-LAG7 | 49,917 | 46,500 | -8,299 | -3,818 | 125/135 | 353/365 | 6 | 56,215 | 56,215 |
| 2018 | COMP-N | 50,129 | 46,314 | -12,087 | -6,250 | 136/156 | 365/365 | 6 | 55,973 | 55,973 |
| 2018 | COMP-RANK | 48,865 | 44,849 | -13,791 | -8,006 | 155/179 | 365/365 | 6 | 55,973 | 55,973 |
| 2018 | COMP-JOINT | 52,496 | 48,295 | -9,922 | -4,855 | 131/142 | 297/365 | 10 | 55,973 | 55,973 |
| 2018 | RANGE-N | 44,368 | 41,153 | -17,693 | -11,998 | 162/203 | 365/365 | 2 | 55,632 | 55,632 |
| 2018 | RANGE-RANK | 44,368 | 41,153 | -17,693 | -11,998 | 162/203 | 365/365 | 2 | 55,632 | 55,632 |
| 2018 | RANGE-JOINT | 44,368 | 41,153 | -17,693 | -11,998 | 162/203 | 365/365 | 2 | 55,632 | 55,632 |
| 2018 | COMP-REV | 48,865 | 44,849 | -13,791 | -8,006 | 155/179 | 365/365 | 6 | 55,973 | 55,973 |
| 2018 | COMP-JOINT-REV | 52,496 | 48,295 | -9,922 | -4,855 | 131/142 | 297/365 | 10 | 55,973 | 55,973 |
| 2018 | COMP-JOINT-LAG7 | 48,464 | 44,092 | -14,230 | -8,813 | 119/145 | 264/365 | 10 | 56,127 | 55,632 |
| 2018 | COMP-JOINT-SHIFT | 51,786 | 48,692 | -8,940 | -3,532 | 79/91 | 297/365 | 10 | 55,973 | 55,973 |
| 2018 | COMP-RANK-LAG7 | 46,435 | 42,653 | -15,389 | -10,313 | 126/159 | 313/365 | 6 | 55,632 | 55,632 |
| 2019 | COMP-N | 48,700 | 45,805 | -6,537 | -6,284 | 127/125 | 365/365 | 6 | 53,346 | 53,346 |
| 2019 | COMP-RANK | 48,700 | 45,805 | -6,537 | -6,284 | 127/125 | 365/365 | 6 | 53,860 | 53,860 |
| 2019 | COMP-JOINT | 47,638 | 45,586 | -5,447 | -7,076 | 86/87 | 286/365 | 10 | 54,143 | 53,029 |
| 2019 | RANGE-N | 51,005 | 46,489 | -7,022 | -3,554 | 186/179 | 365/365 | 2 | 51,005 | 51,005 |
| 2019 | RANGE-RANK | 51,005 | 46,489 | -7,022 | -3,554 | 186/179 | 365/365 | 2 | 51,005 | 51,005 |
| 2019 | RANGE-JOINT | 51,005 | 46,489 | -7,022 | -3,554 | 186/179 | 365/365 | 2 | 51,005 | 51,005 |
| 2019 | COMP-REV | 48,700 | 45,805 | -6,537 | -6,284 | 127/125 | 365/365 | 6 | 53,860 | 53,860 |
| 2019 | COMP-JOINT-REV | 47,638 | 45,586 | -5,447 | -7,076 | 86/87 | 286/365 | 10 | 54,143 | 53,029 |
| 2019 | COMP-JOINT-LAG7 | 51,836 | 48,088 | -5,293 | -2,372 | 169/159 | 328/365 | 10 | 52,706 | 52,589 |
| 2019 | COMP-JOINT-SHIFT | 48,712 | 44,075 | -0,802 | -7,500 | 0/1 | 286/365 | 10 | 54,143 | 53,029 |
| 2019 | COMP-RANK-LAG7 | 51,005 | 46,489 | -7,022 | -3,554 | 186/179 | 365/365 | 6 | 51,641 | 51,641 |
| 2020–21 | COMP-N | 46,984 | 44,602 | -14,350 | -8,955 | 143/226 | 731/731 | 6 | 57,362 | 57,362 |
| 2020–21 | COMP-RANK | 47,830 | 45,349 | -13,539 | -8,044 | 133/212 | 731/731 | 6 | 57,362 | 57,362 |
| 2020–21 | COMP-JOINT | 47,830 | 45,349 | -13,539 | -8,044 | 133/212 | 690/731 | 10 | 57,555 | 57,362 |
| 2020–21 | RANGE-N | 57,362 | 54,311 | 0,000 | 1,056 | 0/0 | 731/731 | 2 | 57,362 | 57,362 |
| 2020–21 | RANGE-RANK | 57,362 | 54,311 | 0,000 | 1,056 | 0/0 | 731/731 | 2 | 57,362 | 57,362 |
| 2020–21 | RANGE-JOINT | 57,362 | 54,311 | 0,000 | 1,056 | 0/0 | 731/731 | 2 | 57,362 | 57,362 |
| 2020–21 | COMP-REV | 47,830 | 45,349 | -13,539 | -8,044 | 133/212 | 731/731 | 6 | 57,362 | 57,362 |
| 2020–21 | COMP-JOINT-REV | 47,830 | 45,349 | -13,539 | -8,044 | 133/212 | 690/731 | 10 | 57,555 | 57,362 |
| 2020–21 | COMP-JOINT-LAG7 | 47,105 | 44,857 | -13,607 | -9,068 | 151/202 | 720/731 | 10 | 59,270 | 59,068 |
| 2020–21 | COMP-JOINT-SHIFT | 45,816 | 42,513 | -17,364 | -11,596 | 251/331 | 690/731 | 10 | 57,555 | 57,362 |
| 2020–21 | COMP-RANK-LAG7 | 47,458 | 44,993 | -13,379 | -9,020 | 142/198 | 731/731 | 6 | 58,829 | 58,829 |

Les plafonds optimisent les réponses connues par cellule, pas un apprentissage causal. Les témoins label-shift et lag sont conservés sans choix opportuniste. Aucun transport. Ne pas raffiner ce simple nombre de composantes sans apporter un nouvel état réellement distinct et répétitif.
