# Cycle 59 · BELLOWS : compression puis libération d'une fourchette

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/212cad315d87f0c05476518cb9c0aeb873c8f7a6/research/s3r_exotic/PROTOCOL_59_BELLOWS.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Trois blocs M1 adjacents par échelle : le bloc intermédiaire fixe des rails avant le dernier bloc. Le token conserve les ratios d'amplitude et les dépassements signés. Les témoins changent uniquement le centre de référence ou enlèvent l'orientation des dépassements.

| Année | Ancre | PIVOT | CUT | BELLOWS | Recentré | Sans signe | Frugal |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,63 % | 53,47 % | 53,55 % | 53,81 % | 53,66 % |
| 2018 | 56,66 % | 57,23 % | 57,29 % | 56,81 % | 56,88 % | 57,15 % | 57,14 % |
| 2019 | 55,60 % | 57,19 % | 57,28 % | 57,17 % | 57,02 % | 57,21 % | 57,20 % |
| 2020 | 56,00 % | 56,58 % | 56,83 % | 56,70 % | 56,80 % | 56,70 % | 56,71 % |
| 2021 | 53,63 % | 53,55 % | 53,81 % | 53,37 % | 53,50 % | 53,53 % | 53,64 % |
| Regroupé | 55,01 % | 55,54 % | 55,71 % | 55,45 % | 55,49 % | 55,62 % | 55,61 % |

**Résultat négatif.** BELLOWS perd −0,27 pp contre CUT (IC95 apparié [−0,43 ; −0,12]) et ne le bat sur aucune année. Les deux témoins atteignent des points supérieurs, sans gain sur CUT. Retenir la largeur et l'orientation du dépassement n'améliore pas ce décodeur sur cet historique. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : référence et amplitude, retour dans la fourchette, symétrie des prix, cas calme, causalité des rails, futur et masque, égalité avec COMPASS pour les bras inchangés, deux replays identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.bellows --out exotic59`. [Provenance et métriques](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** au prochain jalon faire un audit transversal des prédictions appariées, des doublons et de la stabilité par année. Identifier les grammaires dont l'avantage dépasse le bruit de comparaison sur ce panel, sans le présenter comme un jeu neuf.
