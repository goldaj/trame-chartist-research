# J+1 · Frontières mensuelles du token-monde

[Préenregistrement](PROTOCOL.md) 9ae9290cd9700c0edb250b8d12ecddc76cc180a8. 16 SHA, quatre actifs BTC/ETH/XRP/LTC, 10 227 dates calendaires contrôlées avec jour de semaine préservé sous lag 7 ; 64 évaluations. COUNT reproduit les huit BA du témoin précédent à l'arrondi affiché. 

| Cible | DEV | LAST | COUNT | EDGE | COUNT-EDGE | COUNT-WEEKDAY | COUNT-LAG7 | COUNT-QUARTER | COUNT-EDGE-WEEKEND |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51.005 % | 51.968 % | 54.696 % | 54.347 % | 54.147 % | 49.412 % | 51.686 % | 51.572 % |
| BTC | 2020–21 | 57.362 % | 59.011 % | 55.958 % | 57.635 % | 55.171 % | 56.063 % | 58.885 % | 50.507 % |
| ETH | 2019 | 56.510 % | 53.396 % | 54.491 % | 47.703 % | 51.935 % | 54.532 % | 52.122 % | 50.906 % |
| ETH | 2020–21 | 55.271 % | 55.506 % | 55.271 % | 54.941 % | 53.807 % | 54.994 % | 55.658 % | 54.346 % |
| XRP | 2019 | 58.100 % | 56.689 % | 58.100 % | 54.532 % | 54.253 % | 57.142 % | 55.920 % | 54.698 % |
| XRP | 2020–21 | 56.684 % | 57.029 % | 56.684 % | 56.730 % | 56.783 % | 57.187 % | 57.273 % | 57.066 % |
| LTC | 2019 | 53.709 % | 54.332 % | 52.102 % | 55.578 % | 52.065 % | 51.847 % | 54.062 % | 55.608 % |
| LTC | 2020–21 | 53.245 % | 51.533 % | 53.875 % | 53.088 % | 51.774 % | 51.474 % | 51.274 % | 53.424 % |

**BTC :** COUNT-EDGE 54,347 % en 2019 contre COUNT 51,968 %, 32R/22H, borne −1,665 pp ; EDGE seul 54,696 %, borne −0,048 pp vs COUNT. 2020/21 COUNT-EDGE 57,635 % contre COUNT 59,011 %, 32R/41H, borne −2,869 ; COUNT-QUARTER ne modifie qu'une décision (dommage). Le témoin EDGE seul a un TRAIN plus court que le lot D1 de calendrier et ne doit pas être comparé directement à son score hors support.

**Autres actifs :** LTC COUNT-EDGE-WEEKEND 53,424 % contre COUNT 51,533 %, 53R/39H, borne exactement nulle, LAST 53,245 %. XRP COUNT-QUARTER 57,273 % contre COUNT 57,029 %, 4R/2H avec borne négative ; ETH une seule réparation avec QUARTER, borne nulle. Aucune borne positive contre COUNT pour les bras calendaires sur les huit fenêtres. Le ciblage des frontières du calendrier ne confirme pas d'effet de régime exploitable, et l'amélioration descriptive localisée ne se transporte pas. Pas de promotion ni 60 % confirmé ; réserve fermée. [Code](run.py) · [Agrégats](metrics.json).
