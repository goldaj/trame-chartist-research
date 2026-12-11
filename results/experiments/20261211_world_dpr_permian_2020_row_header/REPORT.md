# WORLD · Permian, étiquette de rangée 2020

**Novembre et décembre qualifiés**, le nouveau parseur reproduit à l’identique le résultat d’octobre. Novembre est revenu sur la reprise bornée. Les deux éditions utilisent un en-tête <code>th</code> en première cellule plutôt que <code>td</code>. Le premier rejeu a aussi mis en évidence une cellule de séparation vide dans l’ancien tableau : la [v2](../../../research/trame_parallel/world_dpr_permian_2020_row_header_v2.py) tolère uniquement cet intercalaire s’il est vide, pas une colonne de données supplémentaire. Empreintes brutes conservées et test de rétrocompatibilité octobre réussi.

Révisions appariées −29 en novembre et −59 en décembre (milliers de barils/jour) ; signe de projection négatif dans les deux éditions. **48 éditions MONITOR 2017–2020 désormais continues**, dont les douze mois de 2020. Prochaine étape : ajouter 2021 avant le rejeu hors 2019, sans nouveau réglage à partir de ces observations. Heures prudentes inchangées. Aucun ajustement, aucune jointure BTC et pas de réserve lue.

Deux sorties v2 identiques sur sources épinglées ; premier parseur conservé (`research/trame_parallel/world_dpr_permian_2020_row_header.py`). Rejeu `PYTHONPATH=. python research/trame_parallel/world_dpr_permian_2020_row_header_v2.py`.
