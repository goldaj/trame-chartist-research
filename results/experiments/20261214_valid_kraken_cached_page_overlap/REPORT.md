# VALID — deux répétitions exactes aux frontières de pages Kraken

Trois pages historiques BTC/USD Kraken déjà en cache. La troisième franchit minuit UTC : le premier contrôle strict l'a signalé et **289 lignes du 18 janvier 2019 sont exclues** avant la déduplication. Sur les **2 711 lignes du 17 janvier**, les pages 2 et 3 recommencent chacune avec la dernière ligne de la précédente, même identifiant et sept champs identiques. Il reste **2 709 événements**, aucun recul d'horloge ni saut d'identifiant au sein de ce préfixe. Ne pas déduire qu'une journée entière ou toute pagination Kraken est complète.

Conserver le curseur natif, filtrer la période UTC avant le calcul des caractéristiques, dédupliquer sur ID et contrôler le contenu. Aucun nouvel appel ni score. Les empreintes des trois réponses sont publiées, pas les transactions individuelles. Reproduction : `python valid_kraken_cached_page_overlap.py kraken_sources`.
