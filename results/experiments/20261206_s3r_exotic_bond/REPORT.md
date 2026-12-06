# Cycle 55 · BOND : faut-il ajouter les mèches au choc ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/cfae327fe578a6fc12c515eb0a37e185cf649044/research/s3r_exotic/PROTOCOL_55_BOND.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Un unique token unit les neuf champs CUT et les douze champs WICK, en plus de PIVOT. Les témoins utilisent des pseudo-mèches, leurs positions roulées ou répètent les champs CUT sans ajouter d'information, à taille égale.

| Année | PIVOT | CUT | WICK | BOND | Pseudo-mèches | Mèches roulées | CUT répété | Mélange fixe |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,63 % | 53,71 % | 53,74 % | 53,56 % | 53,65 % | 53,61 % | 53,62 % |
| 2018 | 57,23 % | 57,29 % | 57,31 % | 57,31 % | 57,02 % | 57,17 % | 57,16 % | 57,24 % |
| 2019 | 57,19 % | 57,28 % | 57,21 % | 57,02 % | 57,14 % | 57,13 % | 57,20 % | 57,21 % |
| 2020 | 56,58 % | 56,83 % | 56,62 % | 56,96 % | 56,81 % | 56,77 % | 56,90 % | 56,65 % |
| 2021 | 53,55 % | 53,81 % | 53,64 % | 53,82 % | 53,80 % | 53,71 % | 53,54 % | 53,65 % |
| Regroupé | 55,54 % | 55,71 % | 55,64 % | 55,71 % | 55,61 % | 55,63 % | 55,63 % | 55,62 % |

**Complémentarité non établie.** BOND (55,7105 %) ne dépasse pas CUT (55,7143 %) au regroupement (IC95 apparié [−0,11 ; +0,11] pp), malgré quatre plis ponctuellement positifs. Il ne bat WICK que trois années sur cinq. L'écart entre BOND et les témoins de même taille ne remplit pas le critère préenregistré. On garde le token compact comme challenger sans ajouter les mèches par défaut. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : dimensions, duplication, validité et neutralité des deux masques, futur, égalité des prédictions des bras CUT/PIVOT et WICK, replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.bond --out exotic55`. [Provenance et métriques](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** faire varier la manière de choisir l'événement. Comparer un choc de prix au pic de volume et à un choc pondéré par le volume, en gardant la même longueur de fenêtre et le même contenu de token après segmentation.
