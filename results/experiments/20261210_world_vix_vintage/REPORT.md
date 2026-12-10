# WORLD · VIX : le millésime est daté, pas horodaté
Trois exportations [ALFRED VIXCLS](https://alfred.stlouisfed.org/series/downloaddata?seid=VIXCLS) des 19, 20 et 23 mars 2020 ont été récupérées. Pour chacune, la dernière date de mesure non vide est la date du millésime elle-même. Cela prouve la présence dans l'archive pour cette date, pas une disponibilité au début de la journée ou à une heure précise. La [documentation ALFRED](https://alfred.stlouisfed.org/help/downloaddata) distingue ces millésimes des dates d’observation.

Le même export [VXVCLS](https://alfred.stlouisfed.org/series/downloaddata?seid=VXVCLS) à trois mois a expiré sur les trois dates, après un essai et une relance bornés. Ne pas joindre la révision actuelle comme substitut pour ce pilote. Aucune prévision du VIX ou de BTC ni lecture de la réserve. La qualification [par date de mesure](../20261210_world_vix_curve/REPORT.md) reste distincte.

Export : `alfredgraph.csv`, arguments `id`, `cosd=2020-03-16`, `coed=2020-03-23`, `vintage_date=AAAA-MM-JJ` ; deux relectures identiques via `python research/trame_parallel/world_vix_vintage.py DOSSIER_DES_CSV`. Noms `ID_AAAA-MM-JJ.csv`. Aucune série de valeurs publiée.
