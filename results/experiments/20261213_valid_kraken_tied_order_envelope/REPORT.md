# VALID · À la même milliseconde, certains retours ne sont que possibles

[Protocole](PROTOCOL.md) puis rejeu hors réseau de la seconde [qualifiée par H+1](../20261213_h1_kraken_one_second_order_slice/REPORT.md). On code les 44 placements et 37 annulations en unités signées, sans taille ni niveau de prix. Tous ont le côté requis. 39 contributions vers l'achat, 42 vers la vente, total final **−3**, invariant au départage. Les 72 mises à jour et rejets restants n’entrent pas dans le calcul.

Sur **57 millisecondes** avec au moins une contribution, **10** contiennent les deux signes et permettent un extrême caché par leurs deux valeurs d’extrémité. Dans **une** d'entre elles, le cumul peut toucher zéro en permutant les événements alors qu'avant et après il garde le même signe non nul. Cela borne ce que le timestamp ne permet pas de décider ; il ne s'agit pas de trajectoires réelles possibles au regard de toutes les contraintes d'un carnet complet.

**Décision :** commencer par des (comptes, bornes, ambiguïté) par tranche terminée, sans faire d’un départage arbitraire une condition de découpage. Le score de direction BTC, la réception et les volumes au carnet restent inconnus. `python check.py <réponse JSON du pilote H+1>`. Aucun nouvel accès réseau ou à la réserve ; aucun prix ou identifiant publié.
