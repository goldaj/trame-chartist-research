# Cycle 42 · DUEL : dominance de deux portions de courbe

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/f910eb5778884ad5f9d2e886a6d02fc44ffff319/research/s3r_exotic/PROTOCOL_42_DUEL.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Deux trajets M1 disjoints et adjacents sont comparés en distribution et à avancement égal aux échelles 5, 10 et 20 minutes. Le témoin inverse la correspondance des points du premier trajet mais conserve ses niveaux et la dominance de distribution. L'autre témoin retient seulement des écarts de moyennes et de niveaux finaux.

| Année | Ancre | PIVOT entier | DUEL | Correspondance inversée | Moyenne et fin | Distribution seule |
|---|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,55 % | 53,41 % | 53,43 % | 53,50 % |
| 2018 | 56,66 % | 57,23 % | 56,54 % | 56,65 % | 56,81 % | 56,61 % |
| 2019 | 55,60 % | 57,19 % | 56,05 % | 56,03 % | 55,72 % | 56,07 % |
| 2020 | 56,00 % | 56,58 % | 55,70 % | 55,46 % | 56,02 % | 55,67 % |
| 2021 | 53,63 % | 53,55 % | 53,42 % | 53,48 % | 53,54 % | 53,46 % |
| Regroupé | 55,01 % | 55,54 % | 55,00 % | 54,95 % | 55,05 % | 55,01 % |

**Résultat négatif.** La comparaison à avancement égal ne bat le témoin inversé que trois années sur cinq. Le primaire n'améliore ni l'ancre ni les écarts simples ; PIVOT reste devant (−0,55 pp pour DUEL, IC95 apparié [−0,91 ; −0,17]). L'ajout d'un contraste apparié ne donne pas de gain par rapport à la seule dominance en distribution. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : inversion de signe, permutation, trajet plat, changement d'échelle, prix futur, masque M1, prédictions de l'ancre DECAY et PIVOT SPLICE reproduites à l'identique, replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.duel --out exotic42`. [Provenance et métriques](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** varier fortement le budget du token en comparant quelques rangs récents à une grille position × largeur, avec témoin de répétition et même décodeur. La question est de savoir si les rangs locaux successifs contiennent du contexte nouveau, pas de répliquer plus de paramètres.
