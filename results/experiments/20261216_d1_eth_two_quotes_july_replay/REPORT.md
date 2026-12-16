# J+1 — Récupérer le mois manquant ne rétablit pas le filtre ETH

Le support complet 2021 passe de **318 à 351 origines** sur 365. Les 33 dates récupérées incluent la continuité au changement de mois ; la variante d’accord ETH/BTC et ETH/USDT ouvre la règle sur 12 nouvelles dates, dont sept changements de direction.

| Classement équilibré de la direction BTC | Cache initial | Juillet ETH/USDT récupéré | TWIN |
|---|---:|---:|---:|
| Année 2021 | 52,381 % | **52,073 %** | 55,698 % |
| 33 origines nouvellement admissibles | 42,669 % | 37,218 % | 42,669 % |

Trois erreurs ont été corrigées et quatre créées sur le nouveau support. Le Brier annuel passe de 0,251310 à 0,251448 (TWIN : 0,249911). Le résultat du premier test ne vient donc pas seulement du trou de juillet. Le très petit groupe récupéré ne permet pas de généraliser le score d’environ 37 %, et aucune sélection de modèle n’est faite dessus.

Validation au bit près : probabilités et décisions inchangées sur l'ancien support, même protocole que [le premier pilote](../20261216_d1_eth_two_quotes_pressure_gate/REPORT.md). Le nouveau ZIP est importé à part, avec l’[empreinte vérifiée](../20261216_world_eth_cover_july_and_autumn/REPORT.md) et aucune modification du cache initial. `PYTHONPATH=. python check.py pression.py racine_trame parent.py loader.py`, précontrôle UTC réussi. Aucun accès à la réserve.
