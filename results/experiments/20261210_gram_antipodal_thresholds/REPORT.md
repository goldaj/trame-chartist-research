# GRAM · Partitions antipodales contradictoires
 
Les mots `0000010` et `0000100` ont même histogramme et bords, mêmes durées unilatérales non ordonnées (2,2,3) et rencontrent tous deux l’égalité simple en position 4. Le premier ferme en position 5, le second reste ouvert. À la première fermeture, les deux partitions du préfixe `00000` sont (2,2,1) et (1,2,2) : le désaccord vient ici simplement du placement du reste. C’est un témoin utile, pas un signal. Sur 32 752 mots, 25 110 ferment (contre 26 680 sans condition d’ordre). La surcouverture potentielle demande un témoin fort : tester **aussi** un bras qui exclut les fermetures à reste non nul, pour isoler les vraies différences entre segments terminés.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/gram_antipodal_thresholds.js) · [Métriques](metrics.json). Deux exécutions identiques, aucun prix ou fit.
