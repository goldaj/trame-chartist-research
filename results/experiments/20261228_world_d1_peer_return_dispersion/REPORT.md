# Dispersion relative des rendements entre pairs J+1

64 ajustements, 354/719 TRAIN et 365/731 DEV, seize empreintes Bitstamp natives vérifiées, 256 fixtures rationnelles exactes. Deux exécutions identiques octet pour octet après correction purement technique du [compteur de fixtures](ERRATUM.md), SHA-256 métriques `16d1786620c0045275792343c34d714afb3a15d295a93c615612f529e78be345`. [Protocole avant résultat](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).

| Actif | DEV | LAST | COUNT | DISP | POS | JOINT | LAG-DISP | LAG-POS | LAG-JOINT |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 52,315 | 50,554 | 52,535 | 51,306 | 47,150 | 46,801 |
| ETH | 2019 | 56,510 | 53,396 | 53,611 | 52,151 | 54,482 | 53,396 | 56,432 | 51,876 |
| XRP | 2019 | 58,100 | 56,689 | 55,784 | 53,250 | 52,232 | 55,581 | 57,383 | 51,968 |
| LTC | 2019 | 53,709 | 53,724 | 56,441 | 53,423 | 48,258 | 53,641 | 52,800 | 52,192 |
| BTC | 2020–21 | 57,362 | 59,011 | 55,156 | 58,110 | 52,753 | 55,253 | 56,094 | 54,438 |
| ETH | 2020–21 | 55,271 | 55,506 | 54,524 | 55,879 | 54,290 | 54,539 | 56,791 | 55,519 |
| XRP | 2020–21 | 56,684 | 57,538 | 56,236 | 58,063 | 57,600 | 56,397 | 56,601 | 53,242 |
| LTC | 2020–21 | 53,245 | 51,533 | 53,637 | 53,378 | 51,476 | 52,203 | 52,126 | 53,062 |

BTC 2020/21 : POS 58,110 % contre COUNT 59,011 %, 32 changements et borne −2,466 points. DISP 55,156 %, JOINT 52,753 %, 302 changements pour JOINT, borne −9,536. Les champs ne sont pas constants : 336/731 dispersions changent par rapport à la veille, 475 positions, 587 états joints. LTC DISP 56,441 % contre LAST53,709 et COUNT53,724 en 2019, bornes +0,068/+0,435 points ; reste descriptif, 2020/21 53,637 % contre LAST53,245 %, borne −1,214 côté LAST malgré borne +0,590 vs COUNT. Pas de transport face au meilleur repère. XRP POS58,063 % en 2020/21 mais borne négative et 2019 53,250 % seulement. Aucun gain transporté.

Limites : alphabets nominaux potentiellement redondants, données Bitstamp recherche non commerciale, aucune première réception attestée, pas de TWIN apparié, DEV réemployés. Pas de nouvelle acquisition, prix brut, poids ou résultat par origine publié. Réserve fermée, aucune promotion.
