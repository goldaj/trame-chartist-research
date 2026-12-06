# Cycle 56 · KNOT : choc de prix ou pic de volume ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/98e7fbd53e251e5ea0270ae3d66eeae2cf65ac7b/research/s3r_exotic/PROTOCOL_56_KNOT.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Mêmes fenêtres, dimensions, champs et seuil que CUT : seul le choix du début du mouvement post-événement change. KNOT pondère le choc de prix par volume relatif. Les témoins utilisent seulement le volume ou désalignent les poids de volume dans la même fenêtre. On garde toutes les origines.

| Année | Ancre | PIVOT | CUT prix seul | KNOT | Volume seul | Poids volume roulés |
|---|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,63 % | 53,60 % | 53,71 % | 53,59 % |
| 2018 | 56,66 % | 57,23 % | 57,29 % | 57,27 % | 57,17 % | 57,35 % |
| 2019 | 55,60 % | 57,19 % | 57,28 % | 57,31 % | 57,42 % | 57,37 % |
| 2020 | 56,00 % | 56,58 % | 56,83 % | 56,82 % | 56,60 % | 56,79 % |
| 2021 | 53,63 % | 53,55 % | 53,81 % | 53,64 % | 53,45 % | 53,58 % |
| Regroupé | 55,01 % | 55,54 % | 55,71 % | 55,67 % | 55,61 % | 55,68 % |

**Résultat négatif.** KNOT change la frontière dans 33 à 37 % des cas selon la fenêtre, mais fait −0,04 pp contre le prix seul (IC95 apparié [−0,15 ; +0,07]). KNOT ne dépasse CUT qu'une année sur cinq, et le découpage à volume désaligné retrouve pratiquement le même score global. Cela n'écarte pas d'autres usages du volume ; dans ce test, ni le volume seul ni sa pondération n'améliore le choix du choc. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : volume constant, déplacement de frontière, échelle des prix et volumes, égalités/choc nul, futur, masque M1, parité avec BOND pour les bras inchangés, deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.knot --out exotic56`. [Provenance, métriques et taux de changement de frontière](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** tester si les trois fenêtres voient le même choc ou trois chocs différents, puis vérifier si cette répétition apporte de l'information au-delà de leurs champs pris séparément.
