# Cycle 47 · SHOAL : excursions par rapport à un centre causal

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/c4b2a26154b281fe5b4d225aee0b997ebb29b57c/research/s3r_exotic/PROTOCOL_47_SHOAL.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Un centre est établi sur les 5, 10 ou 15 premières minutes de l'heure. Sur la partie suivante, le token encode durée et aire de la phase terminale, plus grande excursion terminée et fréquence des changements de signe. Le témoin retourne les points précédant le dernier et conserve le niveau terminal ainsi que l'histogramme.

| Année | Ancre | PIVOT | SHOAL | Préfixe retourné | Sans segmentation | Frugal |
|---|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,66 % | 53,57 % | 53,46 % | 53,55 % |
| 2018 | 56,66 % | 57,23 % | 56,53 % | 56,68 % | 56,72 % | 56,67 % |
| 2019 | 55,60 % | 57,19 % | 55,62 % | 55,59 % | 55,61 % | 55,69 % |
| 2020 | 56,00 % | 56,58 % | 55,63 % | 55,96 % | 56,01 % | 55,81 % |
| 2021 | 53,63 % | 53,55 % | 53,40 % | 53,53 % | 53,58 % | 53,45 % |
| Regroupé | 55,01 % | 55,54 % | 54,91 % | 55,01 % | 55,02 % | 54,98 % |

**Résultat négatif.** La segmentation en excursions ne bat les deux témoins que deux années sur cinq. Avec −0,10 pp contre préfixe retourné et −0,11 pp contre les niveaux statiques, il n'y a pas d'avantage attribuable à l'ordre dans cet encodage. PIVOT reste devant (−0,63 pp pour SHOAL, IC95 apparié [−1,02 ; −0,24]). Aucun seuil de 60 % atteint ou confirmé.

Contrôles : égalité des maxima départagée par la dernière excursion close, inversion des signes, zéro, histogramme du préfixe, intervention sur prix futur, masque M1, prédictions de l'ancre et PIVOT inchangées, deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.shoal --out exotic47`. [Provenance et métriques](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** tester si les plus hauts et plus bas à l'intérieur des bougies M1 déjà clôturées contiennent une information que les points de clôture laissent invisible, à dimension égale et avec un témoin de pseudo-mèches.
