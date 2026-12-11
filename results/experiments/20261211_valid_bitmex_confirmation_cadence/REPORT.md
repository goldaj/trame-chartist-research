# Les fréquences de confirmation BitMEX s’expliquent surtout par les marges du jour

Rejeu des six jours du [parseur](../20261211_gram_bitmex_confirmation_replay/REPORT.md). Pour chaque jour, 250 permutations de polarité de l'intérêt ouvert, sans modifier l'instant des changements, les nombres de signes +/−, les zéros, les trous ni le flux de prime. Échantillon et coupures identiques. Les permutations sont un témoin descriptif de synchronisation des signes, pas un modèle nul confirmatoire qui préserverait toute l'autocorrélation.

**Cinq jours sur six** : le nombre de tokens frais appartient à la bande centrale de 95 % des permutations. Les deux jours pauvres (5 et 35 tokens) restent pauvres sans association directionnelle : médianes de 5 et 32 tokens, bien que les deux flux varient presque chaque minute. Le 1er septembre 2020, le frais (178) est sous cette bande ([181,45 ; 211]), pas au-dessus. Le nombre de tokens ne permet donc pas de soutenir un excès de confirmations informatives. Il faut distinguer le volume de frontières et leurs effets sur des erreurs de prévision, et tester un témoin qui préserve aussi la durée des séquences avant généralisation.

Rejouer `python audit.py <run.py du parseur> cache-19-21/*.csv.gz cache-20/*.csv.gz`. Aucun prix, compte, prévision ou donnée réservée publié.
