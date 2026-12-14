# VALID — agrégation exacte des états, publication retardée

Sur 8 759 heures 2021 BTC/USD Bitstamp, l'agrégation des pas minute conserve les **8 755 fusions** et les deux états extrêmes à toutes les limites de bloc. Réinjecter à la place le seul signe du rendement de bloc ne conserve que **6 276** fusions à 5 minutes et **795** à 15 minutes. Ce dernier contraste compare des informations différentes, pas des modèles.

Pour la composition exacte, si on ne voit que la clôture du bloc, publier l'événement à cet instant ajoute une attente médiane **2 min (max. 4)** à 5 minutes ou **7 min (max. 14)** à 15 minutes. La minute réelle coïncide avec la clôture seulement 1 724/8 755 (19,69 %) ou 256/8 755 (2,92 %). Garder séparés l'intervalle de l'événement et la première disponibilité du token ; ne pas réutiliser l'état final comme information au début du bloc.

Ce résultat porte sur la compression et l'horloge, pas la direction BTC. Reproduction : `python valid_saturated_walk_clock_intervals.py BTCUSD_bitstamp_1min_2021.csv.gz`, helpers joints, empreinte et borne 2022 vérifiées.
