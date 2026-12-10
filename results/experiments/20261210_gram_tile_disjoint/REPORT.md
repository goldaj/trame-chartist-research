# GRAM · Pavages sans joint partagé

Sur 59 049 mots, 294 atteignent l’opposition de parité. Exiger un couple de pavages sans coupure intérieure commune n’en conserve que **36**, tous à la longueur 9 ; 258 disparaissent, aucun n’est retardé. Exiger que *tous* les couples opposés soient disjoints donne exactement les mêmes sorties sur cet univers : le second bras est un alias ici, pas une grammaire de plus. Le contrôle par préfixe et par inversion des signes réussit pour chaque mot. Exemple retenu : `----0-000-`, où le conflit initial et la règle disjointe ferment à la neuvième lettre (dixième lettre hors fermeture).

Il s’agit d’un filtre de sélection sur ce support, pas d’une nouvelle horloge ; ne pas relancer deux ajustements qui seraient identiques au même masque. Aucune mesure de marché ou de direction. Deux calculs synthétiques identiques. Rejouer : `node research/trame_parallel/gram_tile_disjoint.js`.
