# H+1 · Kraken : une voie bornée pour l’écart future–spot en 2021

L’API officielle [Market Analytics](https://docs.kraken.com/api-reference/analytics/market-analytics) permet de fixer un début et une fin. Six sondes publiques, sans identifiant : **PI_XBTUSD**, deux fenêtres de 48 heures en septembre 2018 et août 2021, intervalle H1, flux écart future–spot, financement et intérêt ouvert.

- **Août 2021, écart future–spot : 49 points** horaires présents, uniques, bornes incluses. **49 points de bord ne font pas 49 intervalles complets.**
- Financement et intérêt ouvert : réponse vide dans les deux fenêtres. Écart future–spot : réponse vide pour septembre 2018.

Ce constat ne dit pas que Kraken n'a pas d'archives de financement : [l’export officiel](https://support.kraken.com/articles/export-historical-funding-rates) est une route différente de ce point Analytics. Ne pas utiliser une réponse non bornée pour cette campagne. Étape suivante pour l’écart : distinguer instant de mesure, début/fin d’agrégat et heure de disponibilité, puis comparer une fenêtre voisine avant tout calcul. [Code](probe.py) · [SHA et comptes](metrics.json), sans observations individuelles ni score.
