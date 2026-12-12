# WORLD — Sur 199 dates, seuls deux épisodes à 10 pb sont confirmés par les deux places

[Protocole](PROTOCOL.md) 1fcf3fa. Empreintes des trois sources vérifiées : 200 fermetures Bitstamp strictement avant 2022 (sur 201 ouvertures positives du [lot précédent](../20261212_world_usdtusd_daily_coverage/REPORT.md)), 240 [Coinbase](../20261212_world_coinbase_usdtusd_direct/REPORT.md), 456 fixings Coin Metrics. Intersection **199** et **197** couples adjacents. Aucun double comptage d'un même jour.

| Appariement | Écart absolu médian | Même signe de variation |
|---|---:|---:|
| Bitstamp / Coinbase | 1,700 pb | 105/197 (53,3 %) |
| Bitstamp / fixing | 1,665 pb | 128/197 (65,0 %) |
| Coinbase / fixing | 0,519 pb | 143/197 (72,6 %) |

Au seuil de 5 pb, les deux places confirment 40 jours de même signe (17 segments contigus) et une seule place franchit le seuil 38 jours. À 10 pb, **3 jours communs sur 17 ayant un dépassement direct (17,6 %)**, regroupés en deux épisodes d'un et deux jours ; 14 jours uniquement locaux. Aucun dépassement de sens contraire entre places aux seuils testés, aucun ≥50 pb. Les nombres de segments sont pour un seuil instantané, **sans** hystérésis ; ils ne sont pas un score de la grammaire.

Les résultats justifient un bras local et un bras partagé séparés. Le noyau partagé à 10 pb est trop rare ici pour un apprentissage directionnel autonome ; le fixing ne doit pas servir de troisième place indépendante. `python check.py` depuis la racine des caches, uniquement agrégats. Aucun score BTC, réserve fermée.
