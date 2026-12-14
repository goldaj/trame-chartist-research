# GRAM — un même rang d'activité ne rend pas deux flux simultanés

Sur **78 400** cas synthétiques, le rapprochement naïf des premiers/deuxièmes/troisièmes signes donne 117 600 accords élémentaires ; seulement 75 936 respectent la marge d'un créneau. Dans **15 920** mots-paires, les rangs montrent au moins un accord alors qu'aucun ne passe la règle d'âge. Ce sont des faux accords **au regard du critère choisi**, pas des erreurs de marché.

Une translation temporelle commune conserve le signe, le rang et les décalages ; seule l'heure de clôture est translatée. Décaler un seul flux de trois créneaux, sans modifier aucun signe, change le nombre de correspondances qualifiées dans 54 888 cas. Ces deux propriétés justifient un champ d'âge/décalage relatif distinct du rang. Ne pas chercher un réappariement a posteriori avec des événements suivants ; l'émission attend ici le dernier membre, sous l'hypothèse synthétique de réception immédiate.

Reproduction : `python gram_cross_stream_skew_age.py`. Pas d'estimation de latence réelle, prix, modèle ni score. Peut servir de contrôle de construction du token multi-actifs.
