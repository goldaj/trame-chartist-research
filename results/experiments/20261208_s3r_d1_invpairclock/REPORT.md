# D1-484 INVPAIRCLOCK — comparer deux fenêtres, pas deux heures affichées

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/invpairclock_d1.mjs). [KIT](https://www.dsn.kastel.kit.edu/bitcoin/) distingue ses moniteurs. Rapprochement de 443 fenêtres [racine](https://github.com/bitcoin-data/bitcoin-stats-archive/blob/dsn-bitcoin-monitoring/invstat.gpd#L35601-L36043) et 380 [moniteur I](https://github.com/bitcoin-data/bitcoin-stats-archive/blob/dsn-bitcoin-monitoring/I/invstat.gpd#L1-L380) en décembre 2021, agrégats horodatés en epoch, droits CC BY 4.0. Les deux journaux restent séparés.

- **377** fenêtres I se recouvrent d'au moins 30 minutes avec leur meilleure fenêtre racine. Recouvrement médian **49,63 min** ; I finit **10,38 min** plus tard (médiane).
- Avec le garde d'une heure, **288 des 377 paires (76,4 %)** ne deviennent pas admissibles à la même heure : I est plus tard dans tous ces cas. Inversement, joindre seulement sur l'heure d'admission donne 376 paires dont **89** se recouvrent au moins 30 min (médiane **22,25 min**). Même étiquette d'heure n’est pas même fenêtre d’observation.
- 191 paires seulement ont des percentiles bloc comparables, strictement positifs et ordonnés. Sur ces paires, l'écart p90–p50 est plus grand chez I dans 46 cas, et la différence médiane I moins racine est **−229 ms**. Périmètre et trafic du moniteur non interchangeables ; pas d'inférence de latence globale ni de disponibilité avant prévision.

Échantillon local à deux semaines et demie, pas de signal directionnel calculé. Deux passes concordantes. Reproduire sur les plages du protocole par `node research/token_grammar/invpairclock_d1.mjs root.gpd I.gpd`. Réserve fermée, aucun ordre.
