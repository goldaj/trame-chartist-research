# VALID · Une fermeture certaine peut arriver à une heure incertaine

Sur 7 776 mots à lettres parfois ambiguës, le calcul exact distingue **2 481 impossibles**, **3 315 possibles mais non garanties** et **1 980 garanties**. Dans 528 de ces dernières, la première date dépend encore du scénario. Retenir la date la plus tardive des scénarios n'autorise jamais à rétro-étiqueter ce qui précède.

Le témoin qui empile les octants possibles annonce 75 fermetures qui ne peuvent survenir dans aucun chemin : il traite deux directions exclusives comme simultanées. Le témoin qui n’empile que les directions forcées manque 750 garanties. Exemple : N ou NO, puis SO, puis E ; les deux trajets ferment à l’arrivée de E, même si ni N ni NO n’est obligatoire. Les deux témoins restent des bornes, non des dates observées.

Vérifié par propagation de masques (au plus 256 états) et par énumération indépendante. Les ambiguïtés simulées sont indépendantes ; un marché avec horloge ou biais commun réclame des scénarios cohérents. Aucun cours ni score. `node run.js` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).