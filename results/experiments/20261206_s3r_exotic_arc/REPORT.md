# Cycle 37 · ARC : des rangs sur une horloge événementielle

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/ac665b7536d2efe98e6f3ccff4e6cede6023f720/research/s3r_exotic/PROTOCOL_37_ARC.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Un token compare le dernier prix à des points répartis dans les derniers 25 %, 50 % et 100 % de la variation réalisée pendant l'heure déjà clôturée. Les témoins placent le même nombre de points dans le temps physique, ou à partir d'une horloge de variation désalignée.

| Année | Ancre | PIVOT entier | ARC | Horloge minute | Horloge désalignée |
|---|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 54,06 % | 53,89 % | 54,03 % |
| 2018 | 56,66 % | 57,23 % | 56,82 % | 57,01 % | 57,30 % |
| 2019 | 55,60 % | 57,19 % | 57,26 % | 57,37 % | 57,03 % |
| 2020 | 56,00 % | 56,58 % | 56,54 % | 56,39 % | 56,03 % |
| 2021 | 53,63 % | 53,55 % | 53,49 % | 53,17 % | 53,04 % |
| Regroupé | 55,01 % | 55,54 % | 55,57 % | 55,52 % | 55,43 % |

**Attribution négative.** ARC dépasse l'ancre de +0,56 pp (IC95 apparié [+0,13 ; +0,97]), mais ne bat l'horloge minute que trois années sur cinq : +0,06 pp (IC [−0,16 ; +0,30]). Écart de +0,14 pp contre l'horloge désalignée (IC [−0,14 ; +0,42]) et +0,03 pp contre PIVOT entier (IC [−0,22 ; +0,31]). L'horloge minute donne même un Brier très légèrement meilleur. La variation comme axe de temps n'est pas isolée comme cause de gain. Aucun seuil de 60 % atteint ou confirmé.

Contrôles de chemin plat, pas constant, variation concentrée, échelle ×3 000, prix futur et masque, parité avec l'ancre précédente et PIVOT, replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.arc --out exotic37`. [Métriques et provenance](metrics.json). Aucun jeu réservé ouvert ni données par cas publiées.

**Suite :** tester si la différence du dernier prix à un centre local est un signal de bord de bougie, en séparant la position de clôture de la déformation du trajet et en comparant plusieurs pseudo-clôtures connues de l'heure courante sans changer la cible.
