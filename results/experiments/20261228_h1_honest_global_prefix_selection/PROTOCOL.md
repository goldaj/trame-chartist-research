# Protocole gelé — transfert H+1 de la sélection globale de profondeur

Transfert du test J+1 `20261228_d1_honest_global_prefix_selection` : compare les mêmes profondeurs globales sans gate de pureté par classe. Cohortes déjà explorées; pas de confirmation indépendante.

- BTC/USD Bitstamp H1, 16 fichiers historiques natifs déjà disponibles SHA-256 dans run.py. Même cible et support que `20261228_h1_honest_prefix_tree`: TRAIN 2018, amorce 33 heures, DEV août-septembre et novembre-décembre 2019; aucun accès à la réserve 2022–26. Les bougies sont closes, cible suivante. 
- Ajustement arbres sur 2/3 TRAIN A, min 10 par enfant, même ordre. Profondeurs 1/2/4/8 évaluées sur le dernier tiers B, arbre fixe. Bootstrap circulaire apparié 1000 blocs 24 h, graine 20261228, quantile1,25 % descriptif (4 candidats). Acceptation si borne >0 et gain brut >=0; maximum BA B parmi acceptés, puis profondeur minimale. Sinon 0. REFIT conserve structure sélectionnée et réestime les décisions sur A+B.
- 10 bras par DEV: LAST-FULL, LAST-A, FULL-PREFIX, A-PREFIX, A-DEPTH1/2/4/8, A-SELECTED, REFIT-SELECTED. Comparer support exact et changements à LAST-FULL et LAST-A; BA, brut, R/H et bootstrap 24h graine20261228+j, borne 5%. Aucune sélection à partir des DEV et aucun autre réglage.
- Vérification synthétique de profondeur et signe du critère; CPU mono-thread 60s maximum, publication agrégats/code seulement; ni prix, poids, prévisions individuelles. Aucun gain confirmé sans validation indépendante et borne ≥60 %, CUT non apparié.
