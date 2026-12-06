# Cycle 38 · SEAM : signal au bord de la clôture H1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/6c0f8d8d0267b13b5c0035d13499d94d3f29cad1/research/s3r_exotic/PROTOCOL_38_SEAM.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Un token compare le dernier point à des médianes de prix des 3, 5, 10 et 20 minutes précédentes, avec une petite marge temporelle. Les témoins utilisent exactement le même procédé, mais déplacé 5 ou 10 minutes plus tôt, ou avec une médiane des trois derniers points plutôt que le dernier seul. La cible H1 reste fixée.

| Année | Ancre | PIVOT entier | SEAM terminal | Pseudo-fin −5 min | Pseudo-fin −10 min | Clôture lissée |
|---|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,44 % | 53,62 % | 53,54 % | 53,06 % |
| 2018 | 56,66 % | 57,23 % | 57,26 % | 56,92 % | 56,78 % | 56,98 % |
| 2019 | 55,60 % | 57,19 % | 56,20 % | 55,68 % | 55,66 % | 55,93 % |
| 2020 | 56,00 % | 56,58 % | 56,20 % | 55,89 % | 55,97 % | 56,08 % |
| 2021 | 53,63 % | 53,55 % | 53,77 % | 53,54 % | 53,54 % | 53,81 % |
| Regroupé | 55,01 % | 55,54 % | 55,33 % | 55,08 % | 55,04 % | 55,12 % |

**Diagnostic non concluant.** SEAM donne +0,31 pp face à l'ancre (IC95 apparié [+0,001 ; +0,59]), mais −0,22 pp face aux rangs seuls de PIVOT (IC [−0,55 ; +0,11]). Le dernier point bat chacun des trois témoins quatre années sur cinq, mais leurs IC appariés recouvrent zéro et aucune des quatre bornes corrigées ne passe le test. Un éventuel gain pourrait venir de la mécanique de la mesure de direction (la clôture courante est commune à la mesure et à la cible), pas d'une direction durable. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : pointe au bord, neutralité d'un trajet plat, échelle ×3 000, prix futur, masque M1, parité avec ARC des prédictions de l'ancre et PIVOT, replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.seam --out exotic38`. [Provenance et métriques](metrics.json), aucune réserve ouverte ni donnée par cas publiée.

**Suite :** tester si un token qui garde à la fois les rangs de PIVOT et le résidu SEAM est réellement complémentaire, face à une répétition de champs de même taille et aux deux encodages séparés.
