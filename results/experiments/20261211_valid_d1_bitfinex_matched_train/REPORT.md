# VALID · Échanger le marché d’ajustement à dates et masque identiques

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_d1_bitfinex_matched_train.py). Deux replays identiques et [modèle initial gelé](../20261211_valid_d1_nominal_bitfinex/REPORT.md) inchangé. Sur 1 281 dates TRAIN communes, 315 clôtures nominales Bitstamp, 321 Bitfinex, **198 en commun**, qui seules servent aux nouvelles têtes ; mêmes étiquettes Bitstamp. Sur 730 dates 2020–21, les quatre bras facteurs ajustement et variables ne sont utilisés qu'aux **184 clôtures communes** ; TWIN ailleurs.

| Source de l'ajustement puis des variables | Précision équilibrée |
| --- | ---: |
| TWIN | 56,403 % |
| Bitstamp → Bitstamp | 56,956 % |
| Bitstamp → Bitfinex | 56,830 % |
| Bitfinex → Bitstamp | 56,830 % |
| Bitfinex → Bitfinex | 56,956 % |
| Bitstamp gelé à 348 exemples → Bitfinex | 57,458 % |

- À variables Bitfinex, une tête appariée Bitfinex gagne **+0,126 point** brut sur une tête appariée Bitstamp, intervalle 95 % apparié [−0,706;+0,893]. Pas d'avantage établi d'un ajustement « du bon marché ». Les deux configurations où le marché est identique donnent le même score équilibré, sans prétendre qu'elles décident partout pareil.
- Comparer la meilleure tête appariée au modèle initial gelé sur le **même masque** donne −0,503 point, IC95 % [−1,429;+0,401]. Réduire de 348 à 198 fermetures et modifier leur sélection est une intervention distincte ; on ne peut imputer cet écart à la provenance seule. Sur son masque natif, la tête Bitfinex appariée 56,805 % n'améliore pas le transfert gelé 57,458 %.

Contrôle de sensibilité, mêmes dates de recherche, pas une confirmation ; aucune ouverture de la réserve. [Métriques](metrics.json).
