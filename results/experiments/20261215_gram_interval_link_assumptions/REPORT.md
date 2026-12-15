# GRAM : lier deux incertitudes crée des signes que les intervalles seuls ne prouvent pas

[Protocole](PROTOCOL.md) · [rejeu](check.js) · [comptes](metrics.json). Sur **400 paires d’intervalles synthétiques**, aucun besoin d’entraîner un modèle.

- Sans hypothèse de dépendance entre les valeurs admissibles : **165** signes robustes.
- Si l’on limite l’écart entre les positions relatives dans les deux intervalles : **225** signes robustes, dont **60** ne le sont plus sans cette hypothèse.
- En imposant la même position relative : **270** signes robustes, dont **105** ne sont plus garantis par les seules bornes.

Exemple : deux intervalles identiques [0,1] donnent un écart forcément nul si leurs réalisations sont forcées égales, et de signe quelconque si elles ne le sont pas. Le [cas BLS de mai à juin 2020](../20261215_world_bls_2020_unemployment_bounds/REPORT.md) est différent : même le produit des intervalles autorise seulement des écarts négatifs [−4,9 ; −0,6] points sous ce scénario, sans avoir à supposer une dépendance. Pour WORLD, conserver le domaine de chaque certificat (`bornes seules` ou `liaison documentée`) et refuser de promouvoir les 60 ou 105 cas supplémentaires si la liaison n’est pas attestée. Robustesse par ensemble, pas probabilité ni score de marché ; réserve fermée.
