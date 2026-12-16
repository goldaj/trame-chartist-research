# WORLD · DVOL : l’API officielle livre des heures dès le 24 mars 2021

Trois requêtes publiques BTC à l’[API historique Deribit](https://docs.deribit.com/api-reference/market-data/public-get_volatility_index_data) ont répondu HTTP 200, sans pagination. Aucun doublon, aucun trou entre les lignes reçues et aucune ligne hors des bornes.

| Fenêtre UTC | Résolution | Résultat |
|---|---:|---|
| 23–31 mars 2021 | 1 h | 192 bougies, du **24 mars 00:00** au 31 mars 23:00 ; aucune ligne pour le 23 |
| 1er avril 00:00 au 3 avril 00:00, inclus | 1 h | 49 bougies continues, 48 si l’on applique une borne supérieure exclusive |
| 1er avril 00:00–02:00 | 1 min | 0 bougie, réponse valide mais vide |

**Le 24 mars est une date présente aujourd’hui dans l’archive, pas une preuve de diffusion le 24.** L’[annonce publique datée du 31 mars](https://insights.deribit.com/exchange-updates/deribit-launches-volatility-index/) reste le premier justificatif trouvé et le masque prudent du 1er avril ne change pas. Le début exact de l’archive avant le 23 n’a pas été vérifié. La réponse minute vide n’implique ni absence de transactions ni vol nulle ; elle empêche seulement de tester l’horodatage début/fin par réagrégation minute sur cette fenêtre.

Piste suivante : comparer l’heure aux résolutions 12 h et 1 jour sur les mêmes jours clos, sans faire d’une correspondance un accusé de réception de 2021. Aucun modèle, aucun score ni donnée de réserve. Empreintes du corps HTTP et diagnostics dans [results.json](results.json) ; aucun OHLC brut publié. [Protocole](PROTOCOL.md) · [Code](check.py) (`python check.py dossier_local_non_public`).
