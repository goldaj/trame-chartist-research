# TWIN recalculé : les 1 826 probabilités historiques sont identiques

[Protocole](PROTOCOL.md) · [Code](check.py). Les 14 champs TWIN-additive et la régression ridge d’origine, pénalité 0,1, reproduisent exactement la colonne de référence du pilote J+1. Recalcul depuis les bougies Bitstamp, avec les entraînements annuels d’origine et leur embargo de 20 jours. Les **1 826** dates, cibles, seuils et probabilités correspondent ; écart numérique maximal **0** pour les calculs en lot.

Le moteur en mode unitaire obtient les mêmes **365 décisions du pli 2021** à partir de **21 jours complets terminant à l’origine**. Il n’a pas besoin de connaître la bougie du lendemain pour produire le score. Écart de probabilité ≤3,34×10⁻¹⁶ avec le calcul en lot. La référence du pli 2021 est gelée à part, empreinte du modèle privé `4995630cc65141550660805def7194a710013ccdaf5331aeeec63c0d5c66a49f` (3 246 jours d’entraînement). Les poids ne sont pas publiés. 

Ce contrôle lève le blocage de réexécution de la référence. Il ne valide pas le pipeline prospectif complet : réception de la dernière bougie UTC, données Bloomberg/Hyperliquid non nécessaires, et politique de cas manquants demeurent séparées. Avant toute collecte de confirmation, préenregistrer le plan, son échéance et les règles de réception. Ne pas réentraîner sur 2022–26.

Depuis les historiques, `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py` ; 0,77 s, aucun accès à la réserve ni publication de cas individuels.