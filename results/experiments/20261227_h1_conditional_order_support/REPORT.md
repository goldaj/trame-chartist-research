# Transfert horaire de l'ordre conditionnel et correction du support

Protocole préalable [c8bd3fb](https://github.com/goldaj/trame-chartist-research/commit/c8bd3fb4343f15fac43add65b008ff1a3f3e87e4). 8751 TRAIN 2018 / 2910 TEST 2019, 16 SHA archives Bitstamp natives. 18 bras, deux exécutions identiques. Fixture exhaustive 256 mots, tailles réalisables et normalisation : PASS. Nulle masse illégale pour LEGAL/EQUAL-MASS ; LAST et BAG de support complet identiques dans les trois modes. 

| Bras | BA % | Borne basse Δ LAST pp | Décisions changées vs NOMINAL | Scores équilibrés différents | Écart maximal score pp |
|---|---:|---:|---:|---:|---:|
| LAST-NOMINAL | 56.004 | 0.000 | 0 | 0 | 0.000 |
| LAST-LEGAL | 56.004 | 0.000 | 0 | 0 | 0.000 |
| LAST-EQUAL-MASS | 56.004 | 0.000 | 0 | 0 | 0.000 |
| BAG-NOMINAL | 52.845 | -4.756 | 0 | 0 | 0.000 |
| BAG-LEGAL | 52.845 | -4.756 | 0 | 0 | 0.000 |
| BAG-EQUAL-MASS | 52.845 | -4.756 | 0 | 0 | 0.000 |
| BAGINV-NOMINAL | 52.685 | -4.733 | 0 | 0 | 0.000 |
| BAGINV-LEGAL | 52.685 | -4.733 | 0 | 2910 | 0.000 |
| BAGINV-EQUAL-MASS | 52.685 | -4.733 | 0 | 2910 | 1.814 |
| BAGTURN-NOMINAL | 52.845 | -4.756 | 0 | 0 | 0.000 |
| BAGTURN-LEGAL | 52.845 | -4.756 | 0 | 2910 | 0.000 |
| BAGTURN-EQUAL-MASS | 52.845 | -4.756 | 0 | 2910 | 2.880 |
| BAGJOINT-NOMINAL | 53.546 | -3.930 | 0 | 0 | 0.000 |
| BAGJOINT-LEGAL | 53.546 | -3.930 | 0 | 2910 | 0.001 |
| BAGJOINT-EQUAL-MASS | 53.546 | -3.930 | 0 | 2910 | 4.076 |
| JOINTLAST-NOMINAL | 55.346 | -1.737 | 0 | 0 | 0.000 |
| JOINTLAST-LEGAL | 55.346 | -1.737 | 0 | 2910 | 0.002 |
| JOINTLAST-EQUAL-MASS | 55.346 | -1.737 | 0 | 2896 | 8.439 |

**Les corrections du lissage changent les scores mais aucune décision H+1.** EQUAL-MASS redistribue mêmes pseudo-comptes sur les 80 cellules possibles de JOINTLAST au lieu de 162 nominales ; 2896/2910 scores équilibrés changent, au maximum 8,439 points. LEGAL change marginalement les 2910 scores, max 0,00234 point. Les trois modes donnent 55,346 % pour JOINTLAST contre LAST56,004 % (borne −1,737 pp). BAGTURN exactement à la BA de BAG52,845 % ; BAGJOINT53,546 %. La correction structurelle est appropriée pour désigner une distribution sur les symboles possibles et peut être importante pour la calibration ; **elle n'est pas le goulot directionnel ici**. Les valeurs sont des scores sous classes équiprobables, pas des probabilités calibrées de marché. Ne pas retuner les pseudo-comptes. CUT non apparié, réserve fermée, aucune promotion. Reproduction `python runner.py <2018H1/Q1-Q2> <2018Q3> <2018Q4> <2019 quatre mois>`.
