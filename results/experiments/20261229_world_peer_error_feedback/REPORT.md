# Feedback des erreurs synchronisées entre actifs J+1

[Protocole](PROTOCOL.md) figé avant calcul (`28c21030ca0d8ae2744e52d2d1f3b977a623a271`). 16 SHA-256 conformes, 32 fixtures, deux replays identiques et 72 évaluations. 179 cibles base TRAIN, 182 routeur TRAIN ; premiers deux points de calibration amorcent les retards. Les décisions et leurs erreurs proviennent des décodeurs fixés en première moitié de 2018 ; les erreurs à t−1 sont connues à t. Hypothèse de disponibilité à la fin de la bougie UTC commune, pas de mesure de latence fournisseur. Le routeur est ajusté en seconde moitié 2018, sans actualisation en DEV. 

| Bras | BTC19 | BTC20–21 | ETH19 | ETH20–21 | XRP19 | XRP20–21 | LTC19 | LTC20–21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 51.005 | 57.362 | 56.510 | 55.271 | 58.100 | 56.684 | 53.709 | 53.245 |
| COUNT | 51.005 | 57.362 | 53.396 | 57.591 | 56.267 | 55.998 | 53.311 | 54.096 |
| STATIC | 51.005 | 57.362 | 53.396 | 57.591 | 56.267 | 55.998 | 53.311 | 54.096 |
| OWN | 48.317 | 52.881 | 53.396 | 57.591 | 56.267 | 55.998 | 51.539 | 52.073 |
| PEERCOUNT | 51.719 | 50.964 | 53.396 | 57.591 | 53.190 | 51.622 | 53.311 | 54.096 |
| PEERIDENT | 49.760 | 50.584 | 51.739 | 54.940 | 54.608 | 52.448 | 55.248 | 51.006 |
| PEERLAG | 49.142 | 52.248 | 53.797 | 52.342 | 55.905 | 52.621 | 53.311 | 54.096 |
| JOINT | 48.565 | 53.166 | 51.798 | 54.207 | 55.234 | 50.373 | 51.411 | 51.209 |
| PEERSIGN | 51.968 | 59.011 | 54.335 | 58.394 | 58.937 | 57.538 | 54.332 | 51.973 |

Précision équilibrée %. Les codes PEERCOUNT et PEERLAG diffèrent sur 512/731 origines BTC récentes, PEERCOUNT et PEERSIGN sur 324/731. Les signaux ne sont donc pas des copies triviales de ces deux témoins. Malgré cette distinction, PEERCOUNT BTC50,964 % (115R/163H, borne −10,315 pp vs COUNT57,362), PEERIDENT50,584 %, JOINT53,166 %, PEERLAG52,248 % ; aucun bénéfice de l'erreur collective. En 2019 LTC PEERIDENT55,248 % vs COUNT53,311 % (23R16H mais borne −1,188) ne transporte pas : 51,006 % récent. Certains routeurs OWN/PEERCOUNT reproduisent exactement COUNT (ETH, notamment). STATIC reproduit les décisions de COUNT pour tous les actifs/fenêtres. Aucun bras d'erreurs n'a de borne positive vs COUNT dans les huit fenêtres.

Le témoin contemporain PEERSIGN atteint BTC59,011 % sur 2020–21 (16R6H, borne +0,609 pp face à COUNT), déjà observé dans la famille des votes. 2019 51,968 % vs51,005, borne −0,806. ETH PEERSIGN58,394 % vs LAST55,271, borne +1,056 mais vs COUNT −0,757. Ce n'est pas le feedback d'erreur, ni un gain transporté aux deux fenêtres. L'information des signes reste un témoin plus prometteur que l'identité des erreurs des pairs. Pas de promotion, réserve 2022–2026 fermée.

[Code](runner.py) · [Métriques](METRICS.json).
