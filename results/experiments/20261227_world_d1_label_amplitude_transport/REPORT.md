# Transport multi-actifs de la pondération par amplitude TRAIN

Protocole avant fit c134ffefb31e2437df2785f5dc790afb576148ec. 80 ajustements, 16 SHA, deux replays identiques et masse par classe conservée. Fenêtres communes 2019 et 2020/21, TRAIN depuis 2018 seulement (362 / 727 origines). Aucun poids sur les tests.

| Cible | Fenêtre | LAST uniforme | LAST grands | COUNT uniforme | COUNT grands | COUNT petits | COUNT retard | COUNT rotation |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019–2019 | 51,005 % | 51,005 % | 51,968 % | 49,925 % | 51,968 % | 52,368 % | 52,285 % |
| ETH | 2019–2019 | 56,510 % | 56,510 % | 53,396 % | 53,591 % | 53,396 % | 54,434 % | 53,396 % |
| XRP | 2019–2019 | 58,100 % | 58,100 % | 56,267 % | 56,923 % | 56,689 % | 56,237 % | 56,267 % |
| LTC | 2019–2019 | 53,709 % | 53,709 % | 53,086 % | 53,086 % | 53,724 % | 54,332 % | 54,557 % |
| BTC | 2020–2021 | 57,362 % | 57,362 % | 59,011 % | 58,094 % | 59,011 % | 59,011 % | 57,901 % |
| ETH | 2020–2021 | 55,271 % | 55,271 % | 55,506 % | 55,271 % | 54,028 % | 56,362 % | 55,560 % |
| XRP | 2020–2021 | 56,684 % | 56,684 % | 57,029 % | 55,311 % | 57,015 % | 54,225 % | 55,820 % |
| LTC | 2020–2021 | 53,245 % | 53,245 % | 51,533 % | 50,932 % | 54,257 % | 51,986 % | 54,109 % |

**Aucun des 32 comparatifs pondérés LAST ne modifie une seule direction** face à son UNIFORM. Contrairement au pilote BTC entraîné depuis 2012 (inversions fréquentes), le TRAIN récent multi-actifs ne reproduit pas l'effet, BTC compris. Cela suggère une dépendance à la composition temporelle plus qu'une règle universelle des grandes amplitudes ; le support et les sources sont aussi distincts, donc pas d'attribution causale. COUNT change davantage : BTC LARGE 58,094 % vs UNIFORM 59,011 %, 131 modifications sur 731, borne −3,123 pp ; SMALL/LAG exact UNIFORM recent. LTC SMALL-COUNT 54,257 % contre 51,533 %, borne +1,336 pp vs UNIFORM mais −1,189 pp vs rotation. Aucun gain transporté contre les témoins préfixés, aucune promotion. TWIN gelé non apparié, réserve fermée. [Protocole](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).
