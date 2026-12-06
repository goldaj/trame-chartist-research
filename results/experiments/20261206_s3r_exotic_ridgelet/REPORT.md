# Cycle 28 · RIDGELET : pics glissants ou derniers segments ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/126d5e9ca81ee9ea6ca9b5bf09aee25163531f1a/research/s3r_exotic/PROTOCOL_28_RIDGELET.md). Les mêmes 43 800 origines BTC/USD Bitstamp H1, cinq plis annuels 2017–21 et embargo de 20 h. Un token compare les excursions signées à trois échelles (5, 10 et 20 minutes) à la variation totale de l'heure déjà clôturée. Les deux témoins de même taille isolent le rôle de la position et celui du signe.

| Année | Ancre + heure | RIFT trié | Pics glissants | Deux fenêtres terminales | Modules glissants |
|---|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,82 % | 53,52 % | 53,68 % | 53,45 % |
| 2018 | 56,66 % | 57,27 % | 56,68 % | 56,85 % | 56,75 % |
| 2019 | 55,60 % | 56,25 % | 55,66 % | 55,68 % | 55,63 % |
| 2020 | 56,00 % | 56,06 % | 55,99 % | 55,92 % | 55,98 % |
| 2021 | 53,63 % | 54,35 % | 53,58 % | 53,66 % | 53,57 % |
| Regroupé | 55,01 % | 55,50 % | 55,03 % | 55,10 % | 55,02 % |

**Résultat négatif.** Gain du candidat primaire de +0,02 pp contre l'ancre (IC apparié mensuel [−0,02 ; +0,06]), et −0,07 pp contre les fenêtres terminales (IC [−0,15 ; +0,004]), devant le témoin fixe une seule année sur cinq. Écart contre RIFT trié : −0,47 pp (IC [−0,81 ; −0,13]). Le témoin terminal seul améliore l'ancre de +0,09 pp (IC [+0,01 ; +0,16]), mais le mécanisme de cette différence n'est pas isolé. Rien ne justifie de promouvoir les excursions glissantes ; pas de validation sur un nouveau lot.

Les contrôles portent sur l'inversion du signe, le renversement de l'ordre des retours, une excursion ancienne que les blocs terminaux manquent, une modification postérieure à la clôture et la parité exacte des prédictions des bras inchangés avec MIRROR. La fixture a été corrigée avant toute lecture de la série BTC : dans sa première version un recul trop précoce annulait le pic positif sur une fenêtre de 20 minutes. Deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.ridgelet --out exotic28`. [Métriques, Brier et empreintes](metrics.json) ; données par cas hors Git.

**Suite :** essayer les innovations par rapport au mouvement de clôture et comparer à une réplication appariée de RIFT. Les pics globaux perdent leur position et le meilleur témoin conserve la proximité de la clôture.
