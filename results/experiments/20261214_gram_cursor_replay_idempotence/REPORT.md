# GRAM — la première frontière ne doit pas dépendre de la pagination

Dans 6 400 scénarios de deux pages, la déduplication sur un identifiant stable et un contenu identique retrouve toujours le préfixe canonique. La concaténation brute déplace la date dans **892** cas, fabrique **908** frontières, en masque **68** et inverse le signe dans **20**. Ces proportions ne modélisent pas un marché ni des fréquences réelles. Deux fixtures rejettent un même identifiant contradictoire et un identifiant manquant sous la règle de consécutivité annoncée.

Exemple : deux ventes puis une reprise suffisent à ne jamais toucher −3 dans le chemin canonique du test. Rejouer la première vente à cause d'un overlap peut pourtant fabriquer un passage à −3 dès la deuxième date. Le signal doit donc qualifier le préfixe avant de calculer la frontière. Ne pas traiter des opérations distinctes au même instant comme des doublons, ne pas déduire d'un trou que rien ne s'est échangé, et ne jamais utiliser une page arrivée après le cutoff comme si elle était connue avant.

Reproduction : `python gram_cursor_replay_idempotence.py`. Aucun prix, aucun modèle ; une base de test pour la pagination historique avant d'élargir un backtest de flux.
