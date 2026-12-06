# Cycle 43 · LOOM : deux rangs ou une grille de 128 ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/338e4b5cebab97e77b0d1b42b33391d171050a35/research/s3r_exotic/PROTOCOL_43_LOOM.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Un token reprend les rangs de clôture à différentes longueurs et différentes positions de l'heure courante. Il contient 2, 8, 32 ou 128 champs, en plus de l'ancre et du masque. Le témoin 128 répète au contraire toujours les huit derniers rangs ; les 128 colonnes du primaire sont toutes distinctes au TRAIN de chacun des plis, alors que le témoin n'en a que huit.

| Année | Ancre | PIVOT | 2 champs | 8 champs | 32 champs | 128 nouveaux | 128 répétés |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,63 % | 53,59 % | 53,25 % | 53,35 % | 53,70 % |
| 2018 | 56,66 % | 57,23 % | 57,18 % | 56,85 % | 56,72 % | 56,98 % | 56,85 % |
| 2019 | 55,60 % | 57,19 % | 56,71 % | 57,35 % | 57,00 % | 57,04 % | 57,55 % |
| 2020 | 56,00 % | 56,58 % | 56,29 % | 56,58 % | 56,72 % | 56,57 % | 56,52 % |
| 2021 | 53,63 % | 53,55 % | 53,48 % | 53,36 % | 53,29 % | 53,26 % | 53,12 % |
| Regroupé | 55,01 % | 55,54 % | 55,40 % | 55,49 % | 55,35 % | 55,40 % | 55,50 % |

**Résultat négatif.** La grille 128 fait −0,10 pp versus les huit rangs de la dernière clôture, et −0,11 pp versus les huit rangs répétés (IC95 apparié [−0,35 ; +0,15]). Elle ne bat ce dernier témoin que trois années sur cinq. Avec ce Ridge et cette cohorte, multiplier les positions et les largeurs ne donne pas un meilleur token. Ce n'est pas un verdict sur la diversité sémantique : tous les champs de la grille sont des variantes du même rang. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : bord exact de la grille, trajet plat, inversion, échelle, intervention future, duplication des champs, masque et parité avec DUEL pour ancre et PIVOT ; replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.loom --out exotic43`. [Provenance et métriques](metrics.json), aucune réserve ouverte ni donnée par cas dans Git.

**Suite :** tester à budget égal une grille véritablement hétérogène (position, pente, retracement, dispersion, densité, volume) face à la grille homogène et à un petit noyau commun.
