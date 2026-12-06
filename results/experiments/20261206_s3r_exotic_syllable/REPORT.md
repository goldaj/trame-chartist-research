# Cycle 34 · SYLLABLE : prédire une lettre n'est pas prédire le prix

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/fdaee4a128a6f9f009dbc6887137d39af49e6b29/research/s3r_exotic/PROTOCOL_34_SYLLABLE.md). Cinq plis annuels 2017–21 ; même cible H1, mêmes seuil, Ridge, embargo de 20 h. Un token de l'alphabet SUFFIX combine rang de clôture et amplitude relative ; la syntaxe échange les mots rares contre des fréquences de transitions courtes.

## Direction du BTC à H1 (43 800 origines)

| Année | Ancre | Bigrammes | Bigrammes symétriques | Unigrammes |
|---|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,45 % | 53,45 % | 53,46 % |
| 2018 | 56,66 % | 56,85 % | 56,81 % | 56,89 % |
| 2019 | 55,60 % | 55,66 % | 55,58 % | 55,62 % |
| 2020 | 56,00 % | 55,91 % | 55,94 % | 55,98 % |
| 2021 | 53,63 % | 53,58 % | 53,56 % | 53,60 % |
| Regroupé | 55,01 % | 55,03 % | 55,01 % | 55,05 % |

Pas de gain attribuable à l'ordre. Primaire à +0,02 pp face à l'ancre, au-dessus seulement deux années sur cinq. Les bornes corrigées des trois comparatifs sont négatives ; aucun 60 % atteint ou confirmé.

## Prochain caractère (43 798 origines admissibles)

| Modèle | Exactitude top-1 | Log-loss (plus bas = meilleur) |
|---|---:|---:|
| Fréquences globales TRAIN | 19,21 % | 2,10619 |
| Dernier caractère | 27,24 % | 1,87803 |
| Deux derniers caractères | 27,17 % | 1,84885 |

La mémoire de deux caractères améliore la qualité des probabilités face à une seule lettre dans les cinq plis, sans améliorer l'exactitude top-1 regroupée. Les fenêtres de définition des lettres se recouvrent, donc cette prédictibilité linguistique n'est pas un gain de direction. Les deux origines sans caractère suivant valide sont gardées dans le test de direction.

Fixtures : sens des transitions, inversion de l'ordre du témoin symétrique, trou sans transition, lissage analytique, modification future, parité avec l'ancre SUFFIX. Deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. Commande : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.syllable --out exotic34`. [Métriques et provenance](metrics.json) ; aucun lot réservé ouvert, sorties par cas hors Git.

**Suite :** ne pas optimiser le score de langue à la place du score BTC. Tester une autre représentation : comparaison des phases de courbe à partir de retours ancrés à des niveaux causaux, dont la longueur de mémoire peut varier fortement.
