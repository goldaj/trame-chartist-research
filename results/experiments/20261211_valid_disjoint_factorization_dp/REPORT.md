# VALID — Rejeu des factorisations par partitions

Pour trouver deux écritures sans type commun, il suffit de parcourir les bipartitions non vides du catalogue et de demander si le montant est atteignable dans chaque moitié. Réciproquement, deux écritures disjointes s’étendent à une bipartition en plaçant arbitrairement les types inutilisés. La récurrence de sommes atteignables reproduit l’énumération GRAM dans les **176 cellules** montant × catalogue. Elle retrouve **68 650** fermetures à travers **335 922** extensions de préfixes.

La première ambiguïté se déclenche sur un ajout de type, sans changer le montant, dans **15 070 préfixes** ; une augmentation de montant peut aussi rouvrir l’état après ambiguïté (**9 516 transitions**). Exemple du plus petit montant ambigu avec 2/3/5 : 5 = 2+3, ou 5 seul. Avec 2/3 seuls il faut d'abord 6. Les comptages de préfixes ne sont pas des nombres de mots complets ni un gain directionnel. Conserver un témoin « instant d’ajout de type » au futur port.

[Protocole](PROTOCOL.md) · [Métriques](METRICS.json) · [Code](../../../research/trame_parallel/valid_disjoint_factorization_dp.js).
