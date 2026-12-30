# Prior causal H+1 sans labels de test

Transfert J+1 (90/180 origines, ici heures), préenregistrement e62ea0f1f4196b748a771aa8c357642af145826f. **Résultat négatif.** 166/166 BA parent et 4/4 STATIC exactes (parité CELL), 20 scores nouveaux dont quatre témoins STATIC, 16 SHA, 896 fixtures et 50 préfixes décisionnels par fenêtre. Deux sorties locales identiques (11,281/11,394 s), SHA256 f021248f9a8a0bf4d3ebe65c1288f0f5f7448bfbb7292eaa4b5faf6fc044a0f7. Réserve fermée.

| MONITOR | Partition | Règle | BA % | Changements vs STATIC | Borne LAST (pp) | COUNT | STATIC | Prior estimé moyen % | Prior réel % (diagnostic) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | COUNT | STATIC | 54.648 | 0 | -2.000 | -2.304 | 0.000 | 49.537 | 47.640 |
| 2019AugSep | COUNT | CAL90 | 54.890 | 26 | -1.879 | -2.199 | -0.360 | 48.855 | 47.640 |
| 2019AugSep | COUNT | ONLINE90 | 53.869 | 28 | -2.918 | -3.217 | -1.560 | 49.952 | 47.640 |
| 2019AugSep | COUNT | ONLINE180 | 54.105 | 23 | -2.661 | -2.907 | -1.258 | 49.894 | 47.640 |
| 2019AugSep | COUNT | LAG7-90 | 53.797 | 27 | -2.935 | -3.215 | -1.575 | 49.948 | 47.640 |
| 2019AugSep | COMPACT | STATIC | 56.753 | 0 | -0.258 | -0.586 | 0.000 | 49.537 | 47.640 |
| 2019AugSep | COMPACT | CAL90 | 56.753 | 0 | -0.258 | -0.586 | 0.000 | 49.696 | 47.640 |
| 2019AugSep | COMPACT | ONLINE90 | 55.438 | 40 | -1.695 | -1.981 | -2.049 | 49.800 | 47.640 |
| 2019AugSep | COMPACT | ONLINE180 | 55.803 | 39 | -1.381 | -1.638 | -1.708 | 49.836 | 47.640 |
| 2019AugSep | COMPACT | LAG7-90 | 55.453 | 36 | -1.591 | -1.873 | -1.935 | 49.797 | 47.640 |
| 2019NovDec | COUNT | STATIC | 56.076 | 0 | -2.699 | -2.709 | 0.000 | 49.537 | 49.139 |
| 2019NovDec | COUNT | CAL90 | 55.889 | 29 | -3.008 | -2.997 | -0.860 | 48.855 | 49.139 |
| 2019NovDec | COUNT | ONLINE90 | 55.843 | 31 | -3.021 | -3.022 | -0.905 | 49.674 | 49.139 |
| 2019NovDec | COUNT | ONLINE180 | 55.929 | 10 | -2.923 | -2.950 | -0.529 | 49.667 | 49.139 |
| 2019NovDec | COUNT | LAG7-90 | 55.774 | 26 | -3.138 | -3.132 | -0.986 | 49.668 | 49.139 |
| 2019NovDec | COMPACT | STATIC | 53.994 | 0 | -5.137 | -5.159 | 0.000 | 49.537 | 49.139 |
| 2019NovDec | COMPACT | CAL90 | 53.994 | 0 | -5.137 | -5.159 | 0.000 | 49.696 | 49.139 |
| 2019NovDec | COMPACT | ONLINE90 | 53.038 | 48 | -6.229 | -6.253 | -1.705 | 49.603 | 49.139 |
| 2019NovDec | COMPACT | ONLINE180 | 53.500 | 40 | -5.760 | -5.777 | -1.189 | 49.653 | 49.139 |
| 2019NovDec | COMPACT | LAG7-90 | 53.427 | 39 | -5.849 | -5.828 | -1.227 | 49.603 | 49.139 |

**Lecture :** TRAIN 49,537% hausses, MONITOR août–sept 47,640% puis nov–déc 49,139%. La moyenne COUNT ONLINE90 estime 49,952% puis49,674%, n'explique pas le premier décalage. COUNT ONLINE180 54,105%/55,929%, STATIC54,648%/56,076%, 23/10 décisions changées (8R15D/4R6D contre STATIC), bornes −1,258/−0,529 contre STATIC. COMPACT CAL90 exact STATIC 56,753% puis53,994%, aucun changement. Les variantes dynamiques COMPACT diminuent aussi la BA. Maximum global 56,753% témoin gelé, 0/20 bornes positives LAST ou STATIC, 0 ≥60. Contrairement à 2015 J1, ne reproduit même pas le gain local. Le mécanisme ne prédit pas forcément un changement dans la relation conditionnelle ; il ne constitue pas un estimateur validé de la prévalence. Ne pas retuner les fenêtres sur ces résultats.
