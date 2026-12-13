# GRAM — la même bougie peut cacher deux orientations opposées

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json) · [Écart d’activité entre les périodes](../20261213_h1_active_minute_period_transfer/REPORT.md)

**25 pas parents, 165 subdivisions admissibles.** La double aire ajoutée en remplaçant le pas parent par deux morceaux vaut leur déterminant. Les interactions avec les autres pas ne changent pas puisque la somme est la même. La subdivision proportionnelle et toute subdivision colinéaire donnent un déterminant nul ; **61** subdivisions de la grille conservent donc exactement l'aire.

Dans **16/25** états parents, deux ordres ou allocations intrabougie donnent des orientations strictement opposées **même sans aller-retour du prix**. Par exemple, pour une baisse de deux unités et une unité de volume, placer le volume avant ou après toute la baisse change la contribution de **−2 à +2** en double aire tout en préservant la bougie parent.

Pour comparer les aires entre M1 et H1, l’interpolation proportionnelle n’est qu’une convention : elle retire, plutôt qu'estime, les courbures invisibles. Un essai exploitable doit garder une même résolution effective, ou extraire séparément l'aire grossière et la correction mesurable sur des sous-bougies réellement renseignées. Ne pas inventer une correction sur les historiques peu actifs. Deux replays exacts ; aucun score BTC ni réserve.