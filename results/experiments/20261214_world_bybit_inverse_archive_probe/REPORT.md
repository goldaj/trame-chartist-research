# WORLD — Bybit liste une archive historique ciblée, livraison non vérifiée

L'[index officiel Bybit BTCUSD](https://public.bybit.com/trading/BTCUSD/) liste des fichiers distincts par jour à partir du **1er octobre 2019**, une granularité plus pratique que l'archive tout-marché de Kraken. Le [premier fichier](https://public.bybit.com/trading/BTCUSD/BTCUSD2019-10-01.csv.gz) n'a pas donné de réponse HTTP exploitable au seul essai borné depuis le cloud. Aucun octet ni fichier de données validé, aucune empreinte, champ de côté ou couverture prouvés. Ne pas assimiler une ligne de catalogue à une observation de marché, ni une erreur de transport à un refus général d'accès.

Même s'il devient accessible, traiter BTCUSD du répertoire des dérivés séparément du BTC/USD spot. Vérifier la nature exacte du contrat, le rôle de `side`, l'unité de taille et les horloges avant d'attribuer un flux signé ou de comparer des seuils. Ne pas réessayer la même requête sur ce cycle. Aucune réserve ni score.

Reproduction : `python world_bybit_inverse_archive_probe.py <sortie privée>`, téléchargement borné par le protocole.
