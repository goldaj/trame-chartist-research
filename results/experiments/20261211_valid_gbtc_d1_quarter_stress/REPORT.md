# Témoin simple GBTC J+1 : deux corrections nettes, fragiles

Rejeu à prédictions fixes du [témoin d'excès simple](../20261211_d1_gbtc_relative_acceleration/REPORT.md), sans nouvel ajustement. Les gains/pertes en décisions sont +2/−0, +0/−0, +2/−1 et +1/−2 du premier au quatrième trimestre 2021. Retirer un trimestre laisse une différence équilibrée de **+0,03**, **+0,67**, **+0,50**, **+1,41 point**, respectivement. La perte Brier baisse dans les quatre cas, de très peu au retrait du premier trimestre. Le premier trimestre apporte les deux corrections nettes ; le témoin est quasi à égalité sans lui.

Le résultat ne justifie pas une promotion ni une recherche du meilleur trimestre. Au mieux, documenter une réplication exploratoire pré-2022 en marche avant avec une année d'apprentissage antérieure ; les années d'apprentissage actuelles ne sont pas un nouveau lot confirmatoire. Il faut une autre source si l'on veut tester la **prime d'origine**, pas seulement le rendement relatif.

Rejouer `python audit.py <run.py du pilote> cache-gbtc.json`. Aucun prix, date de correction individuelle ou résultat par jour publié.
