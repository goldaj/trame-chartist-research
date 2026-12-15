# GRAM — Une rotation complète ferme plus tôt que l’horloge sur 36 chemins sur 90

Dans les 90 permutations synthétiques de deux occurrences de chacune de trois catégories, **36 ferment après trois éditions** parce que tous les types ont été vus. **36** ferment après quatre pour les deux raisons, **18** seulement parce que le délai est écoulé. La demande agrégée est constante dans cet essai.

Les séquences **0,1,0,2,1,2** et **0,0,1,1,2,2** ont le même histogramme et une première frontière à quatre. La première a vu les trois types à cette frontière, la seconde seulement deux. Une coupe calendaire avec un indicateur de présence les distingue aussi, ce n’est donc pas un avantage du découpage à cet instant. En revanche, quand la rotation ferme à trois, le témoin fixe à quatre attribue le même bitset aux deux cas et n’émet pas de frontière plus tôt. Le test isole ainsi **le contenu du token** (diversité observée) de **son instant de sortie**.

630 préfixes et 630 insertions d’une édition indisponible passent : les frontières déjà fermées ne bougent pas et un résultat non disponible ne compte pas comme un nouveau participant. L’expiration est en nombre d’éditions valides, pas en jours civils. Une application réelle devra fixer sur TRAIN un type de dominance calculé à partir de parts compétitives homogènes (voir [audit de dénominateur](../20261215_world_treasury_bid_coverage_definition/REPORT.md)) et mesurer le surcroît par rapport au témoin à coupe fixe au même instant de prévision. Rien ici ne mesure la direction d’un marché.

Rejeu `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
