# Cycle 50 · PRISM : six grammaires valent-elles mieux qu'une ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/c94fb2241fd2993f7099aa1fd716f07e4b4765af/research/s3r_exotic/PROTOCOL_50_PRISM.md). Appariement des mêmes 43 800 origines BTC/USD Bitstamp H1 sur cinq plis 2017–21 ; mêmes labels et seuils TRAIN. Les six sources sont MOORING, SUFFIX, RIFT trié, WICK, GATE linéaire et ENAMEL frugal. Pour chaque année, le mélange est entraîné sur des prévisions déjà hors échantillon d'années antérieures, avec embargo de 20 h. Il démarre à poids égaux en 2017. Aucun nouveau prix chargé. Six empreintes amont vérifiées contre les rapports publiés.

| Année | Ancre | PIVOT | WICK | WICK/GATE 50/50 | Six poids égaux | PRISM |
|---|---:|---:|---:|---:|---:|---:|
| 2017 | 53,46 % | 53,46 % | 53,71 % | 53,70 % | 53,66 % | 53,66 % |
| 2018 | 56,66 % | 57,23 % | 57,31 % | 57,34 % | 57,11 % | 57,05 % |
| 2019 | 55,60 % | 57,19 % | 57,21 % | 57,29 % | 56,41 % | 56,36 % |
| 2020 | 56,00 % | 56,58 % | 56,62 % | 56,62 % | 56,12 % | 56,47 % |
| 2021 | 53,63 % | 53,55 % | 53,64 % | 53,48 % | 53,44 % | 53,43 % |
| Regroupé | 55,01 % | 55,54 % | 55,64 % | 55,63 % | 55,30 % | 55,36 % |

**Résultat négatif.** La baisse de poids accordée notamment à MOORING donne seulement +0,05 pp contre la moyenne uniforme, et PRISM ne dépasse WICK ni la paire WICK/GATE dans aucune année (IC95 apparié face à WICK [−0,59 ; +0,02] pp). La diversité des grammaires n'est pas en soi une source de progrès. À cinquante cycles, le meilleur point descriptif de ce panel est WICK avec 55,64 % ; cet historique réutilisé n'est pas un test indépendant. Aucun passage à 60 % atteint ou confirmé.

Contrôles : simplexe et prévisions bornées, cas de sorties identiques, embargo de la combinaison, intervention future, empreintes et replay octet pour octet. Python 3.12.16 / NumPy 2.3.5. Après avoir rejoué les expériences sources dans exotic26/33/35/40/44/48 : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.prism --out exotic50`. [Provenance, métriques et poids](metrics.json), données par cas hors Git, aucune réserve ouverte.

**Suite :** tester si un token de sortie qui distingue l'amplitude relative et le signe peut servir à l'apprentissage tout en conservant exactement l'évaluation directionnelle H1. Comparer à un décodeur binaire entraîné sur les mêmes champs, sans déplacer le seuil ni retirer d'origine.
