# WORLD — la page pleine Kraken double le nombre d'événements utiles

Dans la même fenêtre stress du 19 mai 2021, deux pages de **1 000 lignes** donnent **1 999 transactions uniques**, contre 999 au [pilote à 500](../20261214_world_kraken_dense_cursor_pilot/REPORT.md). L'unique chevauchement est exact sur tous les champs et la série dédupliquée n'a aucun saut d'identifiant ni recul temporel. Portée depuis l'ancre : **13 min 06 s** contre **4 min 21 s** (×3,02 sur cette fenêtre, pas un débit généralisable), pour **9,36 s** de requêtes contre 10,08 s. Les 2 000 lignes avaient un côté.

La page pleine est donc plus efficace sur ce test. Une vraie acquisition pré-enregistrée doit borner le quota total, documenter la distribution des durées et arrêter si les répétitions divergent ou si la réception n'est pas suffisamment qualifiée. Ces deux requêtes ne livrent ni une heure entière, ni une validation de densité annuelle, ni un horodatage de réception indépendant.

Reproduction : `python world_kraken_dense_page_capacity.py` (deux GET au plus, module auxiliaire). Aucun prix individuel, score ou accès à la réserve.
