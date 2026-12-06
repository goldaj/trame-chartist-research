# Cycle 51 · ORIEL : apprendre l'amplitude, prédire la même direction

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/6733d8ae0694e15c874ebe53e456b99542cfeb8a/research/s3r_exotic/PROTOCOL_51_ORIEL.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Mêmes champs PIVOT, même hausse/non-hausse, mêmes origines et même seuil. ORIEL apprend quatre classes qui séparent petites et grandes amplitudes relatives par signe, puis additionne les deux probabilités de hausse. Le témoin à quatre classes découpe les signes sans lire l'amplitude, sur un bit de hachage horaire déterministe. Seul l'apprentissage change, la cible de score reste identique.

| Année | Ancre | PIVOT Ridge | Softmax binaire | Quatre classes bruitées | ORIEL |
|---|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,64 % | 53,70 % | 53,59 % |
| 2018 | 56,66 % | 57,23 % | 57,00 % | 56,97 % | 56,89 % |
| 2019 | 55,60 % | 57,19 % | 56,94 % | 56,79 % | 56,81 % |
| 2020 | 56,00 % | 56,58 % | 56,65 % | 56,44 % | 56,46 % |
| 2021 | 53,63 % | 53,55 % | 53,66 % | 53,48 % | 53,52 % |
| Regroupé | 55,01 % | 55,54 % | 55,52 % | 55,41 % | 55,39 % |

**Résultat négatif.** L'auxiliaire ne bat jamais le softmax binaire en précision équilibrée annuelle ; l'écart regroupé est de −0,13 pp (IC95 apparié [−0,28 ; +0,02]). Il ne fait pas mieux que les classes à amplitude factice. La subdivision en amplitude telle que testée n'apporte donc pas de gain directionnel. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : somme des probabilités, signe exactement préservé dans les classes auxiliaires, normalisations causales et médianes de TRAIN, bras de référence identiques à PRISM, deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.oriel --out exotic51`. [Provenance et métriques](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** revenir à un centre de courbe robuste et distinguer un choc qui domine sa fenêtre d'un choc absorbé dans les minutes suivantes, avec un témoin qui maintient signe et taille du choc sans sa trajectoire de récupération.
