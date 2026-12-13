# VALID — Une fausse harmonisation des seuils bouleverse les désaccords

Sur **25 391 heures** identiques en date et en étiquette avant 2017, le seuil historique interne de CUT dépasse celui des lecteurs OOFSEED de **4,928 à 11,817 points de probabilité**, médiane **6,858**. Remplacer le seuil sans transformer l'échelle des autres lecteurs fait basculer leurs décisions seulement vers non-hausse :

| Lecteur | Bascules dues au remplacement brut | Désaccords avec CUT au seuil brut | Désaccords en conservant la décision d'origine |
|---|---:|---:|---:|
| Rangs | 10 725 (42,24 %) | 10 993 | 5 124 |
| Corps 4 h | 12 423 (48,93 %) | 12 606 | 7 879 |
| Corps/mèches typés | 22 863 (90,04 %) | 12 677 | 12 498 |
| Fractions de volumes | 11 221 (44,19 %) | 12 818 | 12 347 |

Exprimer chaque prévision comme un écart signé à son **propre** seuil préserve exactement ses décisions. Ce n'est pas une calibration ni une justification pour comparer directement les distances numériques entre familles. Pour entraîner un arbitre, partir des décisions réellement émises à la même date, et séparer éventuellement leur confiance avec une calibration explicitement ajustée au passé. Ne pas prendre les désaccords créés par la substitution brute pour de nouvelles erreurs corrigeables.

[Protocole](PROTOCOL.md) · `OPENBLAS_NUM_THREADS=1 python run.py` après génération des deux banques privées. Les étiquettes sont vérifiées pour l’alignement, pas utilisées pour un score ; ni 2017–21 ni réserve lue.