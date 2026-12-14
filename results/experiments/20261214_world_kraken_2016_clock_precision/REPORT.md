# WORLD — la précision d'horloge explique une part du rapprochement manqué

Les deux interfaces Kraken ont de nouveau renvoyé 88 exécutions. Par prix et quantité, 82 clés sont communes : **78 associations uniques** et 4 clés ambiguës laissées de côté. En comparant indépendamment leurs horloges, les 78 écarts signés sont entre **−157 et +190 ns** (médiane −9 ns), aucun à zéro à la nanoseconde, tous à moins de 0,5 µs. Les 37 correspondances strictes du [contrôle précédent](../20261214_world_kraken_2016_clock_coverage/REPORT.md) dépendaient donc d'une décision d'égalité après arrondi, pas d'un décalage d'une minute ou d'une absence de flux signé. L'appariement reste à vérifier sur de nouvelles fenêtres indépendantes.

Sur les 88 observations PostTrade, l'heure affichée de publication est exactement égale à l'heure affichée de transaction. Ce champ ne mesure pas un délai de réception et ne prouve pas une publication sans latence. Conserver un embargo explicite ; ni réception historique, ni couverture pour backtest, ni gain de prévision ne sont établis.

Reproduction : `python world_kraken_2016_clock_precision.py` (deux requêtes et module auxiliaire inclus). Aucun prix, variation par ligne ni donnée de compte publié.
