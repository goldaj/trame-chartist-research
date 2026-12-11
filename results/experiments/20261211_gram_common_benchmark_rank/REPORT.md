# GRAM · Le rang ne doit pas changer de référentiel en cours de token

La [rotation BTC–actions](../20261211_d1_equity_rank_switch/REPORT.md) utilisait un univers constant. Dans un token-monde, la disponibilité peut au contraire changer entre deux instants. Comparer les rangs après avoir fixé les **identités rivales communes**, avec au moins deux rivaux, évite qu'un changement de couverture soit présenté comme un changement de marché.

Sur **30 976** cas synthétiques de deux instantanés à quatre rivaux, le classement naïf imprime **2 178 rotations** ; **1 344 (61,71 %)** n’ont pas deux rivaux partagés et **192** n’en ont aucun. Sur l’intersection on retrouve **1 826 rotations** vérifiées, dont **992** que le rang sur les univers variables ne voit pas. Les 992 rotations concernent l’intersection, pas l’ensemble du marché. Chaque identité commune participant à une rotation stricte change de côté, vérifié par énumération et par réflexion.

Pas de fréquence de marché ni de score. Pour un futur test, publier taille et composition de l’intersection, mesurer le changement de couverture séparément, et ne pas transformer une fermeture d’un marché en vote. [Protocole](PROTOCOL.md) · [Code](common_universe.cjs).
