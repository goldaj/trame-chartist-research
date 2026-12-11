# GRAM · Les proxys peuvent confirmer une relève à des instants différents

La lettre précédente testait un [changement commun sur une transition](../20261211_gram_proxy_fixed_turnover/REPORT.md). La nouvelle frontière clôt lorsque chaque lecture a vu son premier initial céder **au moins une fois depuis l’ouverture**, même si l’un des premiers revient ensuite. Elle distingue « c’est arrivé sur chaque lecture » de « c’est encore le cas sur toutes maintenant ».

Sur **512 séquences** à trois lectures, **343** segmentent avec mémoire, contre **169** pour chacun des témoins, simultané et changement encore actif. **96** séquences ne segmentent qu’avec mémoire. Exemple : après ouverture, aucune lecture ne quitte d’abord son premier ; au pas suivant les lectures 1 et 2 le quittent ; ensuite 2 revient mais 3 quitte le sien. La mémoire ferme alors le mot, sans prétendre que les trois lectures sont sorties simultanément.

**2 048 préfixes** vérifiés, sans changement rétroactif. Pour le marché, il faudra limiter la durée du segment, garder les états inconnus, comparer à cadence et couvertures appariées, et ne jamais compter un départ ancien comme frais. [Protocole](PROTOCOL.md) · [Code](async_proxy_handoff.cjs). Aucun fit ni score.
