# GRAM — shrinkage du code conjoint de neutralité vers ses marges

**Non promu.** L'interpolation ne confirme pas de gain directionnel ou probabiliste face aux témoins. 1/54 seulement a une borne BA strictement positive conjointement LAST et COUNT, de justesse, en 2019 ; sa propre borne vs joint, nul et perte propre ne confirme pas. Aucun score ≥60 %. Les poids ne sont pas retouchés.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](aggregates.json). Gel `3adef1fce383455736019324d5beafa312664f56`. 84/84 BA parent exactes, 54 politiques nouvelles sans nouvel alphabet, 138 scores/rejeux. Données Bitstamp D1 strictement avant 2022, mêmes cohortes, TRAIN uniquement ; réserve fermée. Brier/log-loss équilibrés par classe, pas probabilités empiriques de hausse.

| DEV | Code | BA % | Borne LAST pp | Borne COUNT pp | Borne joint pp | Borne Brier LAST ×1000 | COUNT ×1000 | Joint ×1000 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | JOINT-ORIENT-MARGINAL | 48,511 | 1,183 | -12,814 | -5,586 | -3,721 | -16,549 | -0,439 |
| 2015 | JOINT-ORIENT-HALF | 48,696 | 0,571 | -13,046 | -4,281 | -5,309 | -17,790 | -0,270 |
| 2015 | JOINT-ORIENT-SHRINK | 48,347 | -0,483 | -13,015 | -4,744 | -6,040 | -17,661 | -0,314 |
| 2015 | JOINT-PERSIST-MARGINAL | 45,354 | -3,031 | -15,221 | -1,047 | -5,304 | -16,177 | 1,321 |
| 2015 | JOINT-PERSIST-HALF | 45,670 | -2,439 | -15,157 | 0,000 | -8,965 | -18,790 | 0,923 |
| 2015 | JOINT-PERSIST-SHRINK | 44,956 | -3,476 | -16,068 | -1,932 | -10,931 | -20,728 | -0,213 |
| 2015 | JOINT-SIDE-MARGINAL | 48,694 | 0,108 | -12,529 | -4,085 | -4,019 | -14,636 | 0,394 |
| 2015 | JOINT-SIDE-HALF | 50,207 | 1,786 | -11,440 | -1,047 | -5,638 | -16,100 | 0,087 |
| 2015 | JOINT-SIDE-SHRINK | 49,327 | 0,358 | -12,018 | -2,500 | -7,059 | -17,224 | -1,139 |
| 2016 | JOINT-ORIENT-MARGINAL | 48,489 | -2,418 | -11,390 | -1,315 | -2,594 | -9,942 | -0,339 |
| 2016 | JOINT-ORIENT-HALF | 48,315 | -3,204 | -11,899 | -0,701 | -3,612 | -11,155 | -0,113 |
| 2016 | JOINT-ORIENT-SHRINK | 48,315 | -3,204 | -11,899 | -0,701 | -4,812 | -12,252 | -1,197 |
| 2016 | JOINT-PERSIST-MARGINAL | 49,212 | -0,718 | -11,801 | -7,661 | -4,118 | -10,762 | -1,613 |
| 2016 | JOINT-PERSIST-HALF | 49,240 | -2,242 | -10,383 | -4,885 | -4,442 | -10,985 | -0,260 |
| 2016 | JOINT-PERSIST-SHRINK | 50,842 | -2,348 | -8,982 | 0,000 | -5,478 | -11,877 | -0,817 |
| 2016 | JOINT-SIDE-MARGINAL | 51,236 | 1,079 | -8,932 | -1,673 | -1,438 | -8,651 | -2,424 |
| 2016 | JOINT-SIDE-HALF | 50,137 | -1,492 | -10,383 | -0,691 | -2,947 | -10,488 | -0,516 |
| 2016 | JOINT-SIDE-SHRINK | 48,919 | -3,774 | -11,860 | -0,848 | -3,990 | -11,426 | -1,753 |
| 2017 | JOINT-ORIENT-MARGINAL | 47,610 | -10,048 | -7,132 | -4,101 | -4,880 | 2,257 | 0,082 |
| 2017 | JOINT-ORIENT-HALF | 48,885 | -8,694 | -6,100 | -2,492 | -6,340 | 1,031 | -0,122 |
| 2017 | JOINT-ORIENT-SHRINK | 48,885 | -8,694 | -6,100 | -2,492 | -7,922 | -0,293 | -0,953 |
| 2017 | JOINT-PERSIST-MARGINAL | 49,455 | -10,471 | -6,121 | -0,972 | -3,826 | 2,828 | -0,068 |
| 2017 | JOINT-PERSIST-HALF | 48,840 | -10,338 | -6,257 | 0,000 | -6,003 | 1,164 | 0,459 |
| 2017 | JOINT-PERSIST-SHRINK | 48,610 | -10,704 | -6,651 | 0,000 | -7,298 | 0,430 | 0,181 |
| 2017 | JOINT-SIDE-MARGINAL | 49,928 | -8,946 | -4,432 | -2,283 | -3,178 | 3,636 | 2,073 |
| 2017 | JOINT-SIDE-HALF | 47,995 | -10,685 | -6,431 | -3,567 | -5,560 | 1,244 | 1,109 |
| 2017 | JOINT-SIDE-SHRINK | 48,164 | -9,372 | -6,422 | -1,976 | -7,029 | 0,050 | -0,167 |
| 2018 | JOINT-ORIENT-MARGINAL | 54,023 | -3,791 | -0,623 | 2,133 | -1,364 | 2,349 | 0,663 |
| 2018 | JOINT-ORIENT-HALF | 52,280 | -7,426 | -4,417 | 0,701 | -2,257 | 1,487 | 0,515 |
| 2018 | JOINT-ORIENT-SHRINK | 52,280 | -7,426 | -4,417 | 0,701 | -2,994 | 1,045 | 0,049 |
| 2018 | JOINT-PERSIST-MARGINAL | 48,775 | -10,953 | -6,833 | 0,069 | -3,386 | -0,247 | -0,497 |
| 2018 | JOINT-PERSIST-HALF | 46,804 | -13,124 | -9,288 | 0,000 | -3,994 | -0,517 | -0,125 |
| 2018 | JOINT-PERSIST-SHRINK | 46,246 | -13,483 | -9,831 | -1,149 | -4,727 | -1,197 | -0,435 |
| 2018 | JOINT-SIDE-MARGINAL | 47,678 | -11,191 | -7,591 | -4,949 | -5,021 | -1,532 | 0,024 |
| 2018 | JOINT-SIDE-HALF | 47,831 | -10,944 | -7,092 | -4,040 | -5,804 | -1,843 | 0,499 |
| 2018 | JOINT-SIDE-SHRINK | 49,913 | -8,965 | -4,983 | -1,954 | -5,738 | -1,549 | 0,790 |
| 2019 | JOINT-ORIENT-MARGINAL | 51,651 | -2,235 | -2,597 | -2,531 | -1,639 | -1,124 | -2,351 |
| 2019 | JOINT-ORIENT-HALF | 52,201 | -2,636 | -1,628 | 0,000 | -1,769 | -1,278 | -1,026 |
| 2019 | JOINT-ORIENT-SHRINK | 52,201 | -2,636 | -1,628 | 0,000 | -2,160 | -1,673 | -0,825 |
| 2019 | JOINT-PERSIST-MARGINAL | 53,379 | -0,923 | -0,948 | -1,949 | -1,598 | -2,514 | -1,446 |
| 2019 | JOINT-PERSIST-HALF | 54,243 | -0,199 | 0,274 | -0,802 | -1,956 | -2,572 | -0,632 |
| 2019 | JOINT-PERSIST-SHRINK | 54,493 | 0,008 | 0,457 | -0,251 | -2,318 | -2,731 | -0,264 |
| 2019 | JOINT-SIDE-MARGINAL | 54,562 | -0,812 | 0,441 | 0,325 | -2,070 | -1,890 | -1,410 |
| 2019 | JOINT-SIDE-HALF | 53,283 | -3,157 | -1,031 | 0,313 | -3,392 | -2,752 | -0,289 |
| 2019 | JOINT-SIDE-SHRINK | 52,984 | -3,136 | -1,051 | -0,300 | -3,903 | -2,970 | -0,008 |
| 2020–21 | JOINT-ORIENT-MARGINAL | 54,619 | -6,643 | -1,504 | -1,862 | -0,076 | 0,061 | -0,682 |
| 2020–21 | JOINT-ORIENT-HALF | 55,348 | -5,245 | -0,610 | -1,028 | -0,473 | 0,058 | -0,260 |
| 2020–21 | JOINT-ORIENT-SHRINK | 54,123 | -7,301 | -2,923 | 0,000 | -0,692 | -0,017 | -0,238 |
| 2020–21 | JOINT-PERSIST-MARGINAL | 53,369 | -7,041 | -3,102 | -1,663 | -1,538 | -1,767 | 0,415 |
| 2020–21 | JOINT-PERSIST-HALF | 54,460 | -6,324 | -1,866 | -0,046 | -2,831 | -2,363 | 0,334 |
| 2020–21 | JOINT-PERSIST-SHRINK | 53,449 | -7,741 | -3,094 | 0,000 | -3,838 | -2,961 | 0,148 |
| 2020–21 | JOINT-SIDE-MARGINAL | 55,731 | -5,845 | -1,097 | -2,738 | -1,893 | -1,302 | -2,321 |
| 2020–21 | JOINT-SIDE-HALF | 55,633 | -6,219 | -1,364 | -2,924 | -2,029 | -1,125 | -0,873 |
| 2020–21 | JOINT-SIDE-SHRINK | 56,648 | -4,844 | -0,467 | -1,450 | -2,732 | -1,674 | -1,503 |

## Lecture

- PERSIST-SHRINK 2019 **54,493 %**, 84R66D vs LAST (59R16D classe0,25R50D classe1), borne +0,0076 pp LAST/+0,457 pp COUNT ; contre joint -0,251 pp (2R2D, quatre changements), nul -1,833 pp. Borne absolue50,934 %. Amélioration vs parent non démontrée ; le même bras récent ne fait que53,449 %, b−7,741 LAST/−3,094 COUNT. En aucun cas résultat à promouvoir.
- SIDE-SHRINK récent **56,648 %** vs joint57,104 %, LAST57,362 %, COUNT52,992 %. Borne -1,450 joint (7R12D), -4,844 LAST, -0,467 COUNT. 257 décisions vs LAST (128R129D), 731/731 poids du joint non nul, poids moyen .785. Le repli progressif étend le recours sans améliorer le joint. Brier .248854, gain inférieur nul vs joint et LAST ; seul vs GAP borne positive .411×10⁻³, pas LONG. Aucun gain transporté.
- 7/54 bornes BA positives LAST,3 COUNT,1 commune,6 joint. Brier :18/54 positives vs joint et13 COUNT ; 0 LAST. Logloss :18 joint,14 COUNT,0 LAST. Réduire une perte d'un modèle faible ne suffit pas. Affinités et corrélations entre variantes excluent de compter ces scores comme réplications indépendantes.
- 6561 fixtures de neutralité et de rotation appariée (distinctions2208/1956/2248),116 contrôles de préfixe, égalité postérieur/decision des parents et deux reprises identiques (~16,570 et16,166 s), FNV `1890ffa9c63e6890`. Pas de prix ni prévision unitaire publiée. 

Conclusion : rejeter le remplacement progressif tel que gelé, ne pas choisir a posteriori le meilleur poids. Le faible support conjoint explique une partie du plafond, mais une interpolation fixe n'identifie pas les corrections utiles.
