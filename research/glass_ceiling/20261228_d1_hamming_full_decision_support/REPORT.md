# Certificat de support complet des noyaux Hamming J+1

Préenregistrement `6fde3326b07f5aa52d788e328e49bf5694192975`, six fits TRAIN historiques, 4096 mots nominaux × cinq noyaux × six = 122 880 décisions comparées exactement, 504 fixtures kernel. Produits croisés BigInt sur densités par classe; concordance numérique avec convolution flottante. Aucun score calculé avec étiquettes DEV. 

| Fin TRAIN | Cas | Clés vues | LOOKUP | DIFF25 | DIFF50 | LOCK25 | LOCK50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2014 | 1062 | 799 | 2035 | 1886 | 1734 | 1726 | 1131 |
| 2015 | 1427 | 998 | 2046 | 2085 | 2075 | 2071 | 2065 |
| 2016 | 1793 | 1152 | 2044 | 1962 | 1932 | 1919 | 1698 |
| 2017 | 2158 | 1267 | 2047 | 2075 | 2028 | 2069 | 1975 |
| 2018 | 2523 | 1383 | 2035 | 1948 | 1889 | 1878 | 1645 |
| 2019 | 2888 | 1488 | 2028 | 1962 | 1885 | 1910 | 1625 |

Les colonnes sont le nombre de mots dont la décision diffère de LAST parmi 4096 nominaux. Contrairement à H+1 où LOCK50 était certifié identique partout, **LOCK50 diffère sur les six fits J+1**, de 1131 à 2065 états. Fin2019 : 1625/4096, dont 585 vus et 1040 non vus TRAIN, 1206 des 2888 cas TRAIN associés. Marge alignée minimale −13,437002% sur 2p−1 (une vraie différence de décision, pas une simple variation de confiance). DIFF50 diffère1885/4096 dont1240 non vus. Ces états nominaux ne sont pas tous nécessairement réalisables ; les cas vus attestent la différence à eux seuls. Le fait que le lissage J+1 ne reproduise pas LAST ne montre pas une amélioration; expérience précédente n'en confirme aucune. La différence H1/J1 est cohérente avec l'orientation plus fragile du dernier signe et différences de support, mais ne dissocie pas causalement leur contribution. Aucun nouveau backtest, pas de réentraînement choisi d'après DEV, code et agrégats seulement. Rejouer `node run.js prefix.csv` lignes1–3654.