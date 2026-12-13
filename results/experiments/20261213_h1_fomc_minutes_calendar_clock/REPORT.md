# H1 · Minutes Fed : erreurs concentrées, mais plafond inférieur à 55 %

Sur 8 759 origines horaires en 2021, CUT atteint **53,813 %**. Les sept heures de publication sont les heures officielles annoncées, pas des réceptions mesurées.

| Après la publication | Heures | Erreurs CUT | Plafond si toutes réparées | Témoins au moins aussi hauts |
|---|---:|---:|---:|---:|
| 3 h | 21 | 12 | 53,950 % | 43/999 |
| 24 h | 168 | 90 | 54,841 % | 0/999 |

Les témoins ont la même taille et le même mois, jour de semaine et créneau UTC par publication. Les 999 tirages recombinent un petit ensemble de dates autour de **sept** documents ; ils ne sont pas 999 réplications du marché et ce n’est pas un test confirmatoire. Ce calendrier semble concentrer davantage d’erreurs, mais même une inversion sélective parfaite n’approche pas 60 %. Aucun texte exploité, aucun système de correction testé, aucune réserve ouverte. Cela ne renseigne pas sur un signal éventuellement présent plus longtemps après publication.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Résultats agrégés](metrics.json) · [Registre des annonces](../20261213_d1_fomc_minutes_calendar_capacity/releases.json). Exécution : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive CUT> releases.json`.