# Cycle 54 · CUT : la frontière du choc compte-t-elle ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/bab858efabeab9cb8e0a690b3b2cb03e325dd536/research/s3r_exotic/PROTOCOL_54_CUT.md). Les mêmes 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; embargo de 20 h. Le primaire court depuis le choc observé jusqu'à la clôture. Les deux témoins gardent taille et âge du choc, diversité des fenêtres et normalisation, mais calculent la somme terminale avec une durée fixée indépendamment du choc courant. Les durées témoins sont apprises sur TRAIN seul ; par exemple, les médianes de TRAIN pour le pli 2021 sont 6, 11 et 22 min.

| Année | PIVOT | CUSHION complet | CUT après le choc | Durée médiane | Durée tirée du TRAIN | Choc répété |
|---|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,70 % | 53,63 % | 53,57 % | 53,45 % | 53,58 % |
| 2018 | 57,23 % | 57,19 % | 57,29 % | 57,14 % | 57,07 % | 57,17 % |
| 2019 | 57,19 % | 57,27 % | 57,28 % | 56,98 % | 57,24 % | 57,09 % |
| 2020 | 56,58 % | 56,91 % | 56,83 % | 56,70 % | 56,53 % | 56,58 % |
| 2021 | 53,55 % | 53,58 % | 53,81 % | 53,57 % | 53,44 % | 53,45 % |
| Regroupé | 55,54 % | 55,68 % | **55,71 %** | 55,54 % | 55,49 % | 55,52 % |

**Critère exploratoire franchi.** CUT dépasse PIVOT de +0,17 pp (IC95 apparié [+0,03 ; +0,32]), la médiane de +0,18 pp (IC [+0,04 ; +0,32]) et la durée tirée de +0,22 pp (IC [+0,09 ; +0,36]), chaque fois sur cinq années sur cinq. Les bornes corrigées (+0,0166, +0,0267 et +0,0810 pp respectivement) sont positives. L'amélioration concerne le taux de bonnes directions à seuil fixé : le Brier n'est pas meilleur que celui de PIVOT. Comme CUT provient d'EMBER sur le même historique, ce n'est pas une validation indépendante ni une preuve de rentabilité. Aucun seuil de 60 % atteint ou confirmé.

Contrôles : durée apprise avant le test, neutralité et somme exacte, conservation des cas, parité avec EMBER pour les bras inchangés, deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.cut --out exotic54`. [Provenance, métriques et distributions des durées](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** garder CUT gelé comme référence exploratoire. Vérifier si les mèches de WICK et la frontière du choc apportent des informations complémentaires, contre le même budget et le même seuil.
