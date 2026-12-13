# H+1 : flux agressif intrahoraire distinct, couverture encore trop faible

Quatre jeudis 2019, **1 180 013** lignes agrégées Binance BTCUSDT, **92 origines** appariées à CUT Bitstamp. Pour chaque fenêtre continue avant l’origine, deux axes sont construits : variation des derniers prix par minute et flux net signé par côté preneur. L’aire à la minute est exactement l’aire de trois blocs agrégés de quatre minutes plus les aires internes des blocs. Le renversement interne change le terme oblique sans changer les blocs.

| Contraste d’aires | Occasions | Erreurs CUT accessibles, baisse/hausse |
|---|---:|---:|
| Ordre observé, signes opposés | 17 | 3 / 3 |
| Ordre inversé dans chaque bloc | 24 | 5 / 1 |
| Ordre observé, sous stress | 5 | 0 / 1 |
| Renversement, sous stress | 1 | 0 / 0 |

Il n'y a **pas de surplus d’erreurs accessibles** dans l’ordre réel sans stress : 6 de chaque côté, composition différente. Sous stress il ne reste qu’une erreur accessible, trop peu pour qualifier un signal. **67,391 % est le score local du repère CUT sur ces quatre dates**, pas celui de la grammaire et pas une confirmation du seuil global. Les plafonds en métriques ne sont pas des scores.

Le côté preneur est une observation distincte des OHLC. En revanche le stress porte sur deux incréments atomiques par minute, pas sur tous les ordres d’exécutions intra-minute. Le timestamp Binance vaut pour les exécutions archivées et non la réception ; la garde de cinq minutes est un choix prudent, pas une preuve de réception. Ne pas augmenter le nombre d'ajustements sur ce petit lot ; la suite utile est d'obtenir une archive avec réception fiable et plus de régimes temporels.

Deux exécutions identiques, SHA des archives et référence dans le [code](run.py). [Protocole](PROTOCOL.md) · [Métriques](metrics.json). `python run.py <CUT.npz> <dossier archives publiques Binance>`. Aucun fit, prédiction par cas ou accès à la réserve.
