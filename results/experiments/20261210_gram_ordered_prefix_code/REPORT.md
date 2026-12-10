# GRAM · Le code ordonné paie un bit que le code libre ne paie pas

Les mots `000231` et `011231` ont mêmes bords et marges triées (3,1,1,1), pour un coût libre de onze bits. Le premier peut réaliser ce coût sans déplacer les symboles ; le second coûte douze bits s’il conserve leur ordre. Seul le second ferme, à la sixième observation. Sur **87 296 mots**, 11 340 satisfont la transition stricte, contre 22 332 si on ferme à la première pénalité sans exiger d’égalité juste avant. Enlever le plafond de majorité ne change aucun résultat à ces longueurs ; garder un témoin plutôt que le présumer utile sur 18 observations.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/gram_ordered_prefix_code.js) · [Métriques](metrics.json). Deux exécutions identiques, aucun prix ou fit. Pour le marché, réserver les quatre classes ordinales avec des seuils antérieurs, et contrôler le coût Huffman non ordonné, le premier préfixe complet et la durée.
