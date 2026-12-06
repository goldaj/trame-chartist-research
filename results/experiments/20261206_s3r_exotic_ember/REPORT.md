# Cycle 53 · EMBER : quelle proportion du choc reste visible ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/fc6be160ac0923ea99f094c007e0f73cabd93e84/research/s3r_exotic/PROTOCOL_53_EMBER.md). 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Mêmes origine, âge et amplitude du choc à trois échelles que CUSHION. Quatre manières de conserver le contexte : proportion restante du choc, mouvement signé qui le suit, niveau résiduel, ou simple duplication du choc. Tous les bras emploient les mêmes rangs PIVOT.

| Année | PIVOT | CUSHION complet | EMBER | Mouvement après choc | Résidu linéaire | Choc répété |
|---|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,70 % | 53,20 % | 53,63 % | 53,69 % | 53,58 % |
| 2018 | 57,23 % | 57,19 % | 57,15 % | 57,29 % | 57,19 % | 57,17 % |
| 2019 | 57,19 % | 57,27 % | 57,20 % | 57,28 % | 57,19 % | 57,09 % |
| 2020 | 56,58 % | 56,91 % | 56,35 % | 56,83 % | 56,72 % | 56,58 % |
| 2021 | 53,55 % | 53,58 % | 53,22 % | 53,81 % | 53,66 % | 53,45 % |
| Regroupé | 55,54 % | 55,68 % | 55,37 % | 55,71 % | 55,64 % | 55,52 % |

**Ratio écarté.** La proportion restante fait moins bien que la somme signée post-choc sur cinq années sur cinq (−0,35 pp regroupé ; IC95 apparié [−0,58 ; −0,12]). La somme post-choc atteint 55,71 % avec neuf champs et dépasse PIVOT sur les cinq plis, mais la comparaison directe de ce témoin à PIVOT ne faisait pas partie des tests préenregistrés. On retient donc une piste pour un test contrôlé, pas une validation. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : cas de compensation, prolongement, dépassement et saturation, symétrie et âge, choc nul, futur et masque via CUSHION, bras inchangés exactement reproduits, et replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.ember --out exotic53`. [Provenance et métriques](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** départager somme post-choc et simple rendement terminal, avec un témoin qui regroupe autant de minutes mais dont la frontière est fixée indépendamment du choc.
