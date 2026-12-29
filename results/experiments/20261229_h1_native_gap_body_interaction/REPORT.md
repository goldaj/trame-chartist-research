# Écart d'ouverture et corps H1 natif

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/c23e1a313dc061bbf66092606c7075c23a7f912d). 16 SHA, train4215, CAL historique4416 exclu du fit, deux cohortes MONITOR 2019 de1335 origines, réserve fermée. 34/34 BA parents reproduites, 16 scores nouveaux (50 évaluations), 25 649 fixtures, 364 préfixes, deux reprises identiques 8,246/8,648 s. SHA-256 du JSON canonique 18cfa5c9aae404366ed0b7db6fa6f060f840ed34c532b939304918f6aedac5c7. Aucun prix ou vecteur par origine publié.

Décomposition exacte en unités entières : G=O−C précédent, B=C−O, G+B=C−C précédent ; elle est invariante en signe et comparaison de magnitude sous changement d'échelle positif. Les écarts natifs ne reconstituent pas les transactions intraheure, ni leur réception. GAP-BODY encode les deux signes ternaires, GAP-DOM le signe du gap et comparaison des modules ; LAG1 et LAG7 substituent le gap précédent ou ancien tout en conservant le corps courant. Tous les codes contiennent LAST. GAP3 seul, BODY3 seul, GAP-COUNT8 et GAP-ABS servent de contrôles.

## Résultats

BA en %, b95 en points (bootstrap apparié circulaire 24 h). R/D vs LAST.

### 2019AugSep

LAST 54,954, COUNT8 55,268 ; 1153/1335 gaps non nuls, 810 différences de code signe gap/corps, 782/742 différences du joint avec témoins retardés. 10/25 vecteurs de décisions distincts ; zéro occurrence inédite sur les huit nouveaux codes. Réparations GAP-BODY par classe 15/0.

| Tête | BA | R/D | b95 vs LAST | b95 vs COUNT8 | b95 vs BODY3 | b95 vs LAG1 | b95 vs LAG7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| GAP3 | 54,954 | 0/0 | 0,000 | -0,632 | -0,798 | -1,247 | -0,623 |
| BODY3 | 55,162 | 15/11 | -0,397 | -0,699 | 0,000 | -0,988 | -0,108 |
| GAP-BODY | 55,162 | 15/11 | -0,397 | -0,699 | 0,000 | -0,988 | -0,108 |
| GAP-DOM | 54,286 | 37/50 | -1,672 | -2,012 | -2,083 | -2,154 | -1,722 |
| GAP-LAG | 55,504 | 20/13 | -0,146 | -0,450 | -0,324 | 0,000 | -0,051 |
| GAP-LAG7 | 54,833 | 17/18 | -0,904 | -1,182 | -0,841 | -1,511 | 0,000 |
| GAP-COUNT8 | 54,954 | 0/0 | 0,000 | -0,632 | -0,798 | -1,247 | -0,623 |
| GAP-ABS | 54,954 | 0/0 | 0,000 | -0,632 | -0,798 | -1,247 | -0,623 |

### 2019NovDec

LAST 57,019, COUNT8 57,022 ; 1099/1335 gaps non nuls, 799 différences de code signe gap/corps, 808/860 différences du joint avec témoins retardés. 10/25 vecteurs de décisions distincts ; zéro occurrence inédite sur les huit nouveaux codes. Réparations GAP-BODY par classe 18/0.

| Tête | BA | R/D | b95 vs LAST | b95 vs COUNT8 | b95 vs BODY3 | b95 vs LAG1 | b95 vs LAG7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| GAP3 | 57,019 | 0/0 | 0,000 | -0,157 | -0,708 | -0,963 | -0,896 |
| BODY3 | 57,049 | 18/17 | -0,631 | -0,667 | 0,000 | -0,843 | -0,758 |
| GAP-BODY | 57,049 | 18/17 | -0,631 | -0,667 | 0,000 | -0,843 | -0,758 |
| GAP-DOM | 57,509 | 47/42 | -0,535 | -0,515 | -0,776 | -0,861 | -0,724 |
| GAP-LAG | 57,235 | 19/16 | -0,519 | -0,522 | -0,481 | 0,000 | -0,596 |
| GAP-LAG7 | 57,164 | 23/21 | -0,531 | -0,551 | -0,481 | -0,815 | 0,000 |
| GAP-COUNT8 | 57,019 | 0/0 | 0,000 | -0,157 | -0,708 | -0,963 | -0,896 |
| GAP-ABS | 57,019 | 0/0 | 0,000 | -0,157 | -0,708 | -0,963 | -0,896 |

## Décision

Les trois têtes GAP3, GAP-COUNT8 et GAP-ABS reproduisent exactement LAST sur 2670 dates, malgré 1153/1335 puis1099/1335 gaps non nuls. GAP-BODY est **identique à BODY3** en décisions dans les deux fenêtres (0 différence), quoique ses codes distinguent le gap courant et retardé sur 782/742 puis 808/860 dates. Les réparations sont toutes classe 0 (15,18), mais 11 puis17 dégradations et bornes négatives : signal insuffisant, pas d'apport indépendant du gap. GAP-DOM 57,509 % novembre–décembre mais 54,286 % août–septembre, toutes bornes négatives. Le meilleur témoin retardé en août–septembre atteint55,504, b95−0,146 face à LAST. Aucun des 16 nouveaux scores à borne positive vs LAST. Ne pas raffiner encore ces signes sur MONITOR ; une éventuelle recherche de nouvelles corrections classe0 doit distinguer information indépendante et réencodage du corps. Pas de transport ni 60 % confirmé.
