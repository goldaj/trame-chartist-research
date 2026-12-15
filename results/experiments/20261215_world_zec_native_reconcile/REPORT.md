# WORLD · ZEC : mêmes clôtures entre deux granularités, volumes différents une fois

Sur 62 jours de ZEC/USDT au comptant, 60 ont suffisamment d'heures valides pour reconstruire une journée UTC. **Les 60 OHLC reconstruits sont identiques aux OHLC publiés, et les 57 signes entre clôtures consécutives coïncident.** En décembre, une ligne hors grille et le manque d'heures valides conduisent à écarter deux jours sans interpolation.

| Mois | Heures valides | D1 comparables | OHLC identiques | Volumes base/cotation et nombre de transactions identiques |
|---|---:|---:|---:|---:|
| Déc. 2020 | 739 | 29 | 29 | 29 pour chacun |
| Janv. 2021 | 744 | 31 | 31 | 30 pour chacun |

La divergence d'activité de janvier se produit malgré une journée complète selon le contrôle horaire. Ne pas traiter volumes et dénombrements H1 et D1 comme parfaitement interchangeables, ni supposer la cause sans données supplémentaires. Le résultat soutient le rapprochement des cibles **de signe** sur ce lot, pas le mélange des volumes, ni la latence en production. Une archive de bougies du même exchange n'est pas une nouvelle source d'information indépendante.

SHA officiels recontrôlés, code en décimal exact, test de retrait d'une heure passé. Aucun entraînement ni accès à la réserve. Rejeu `python check.py <archives D1> <archives H1>`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).