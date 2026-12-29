# WORLD J1 · la durée des excursions des pairs ne transporte pas un gain

[Protocole avant calcul](PROTOCOL.md), commit `891867b078057aff52c131965690192c9c947bbc`. 16/16 SHA de source exactes, 148 origines TRAIN, 365/731 origines test communes par actif, 25 815 fixtures et 188 contrôles de préfixe. Deux relectures exactes (11,988/11,421 s ; SHA-256 `c91a71effe3429055dfa3e7abd833bc65f5680b943e8d82e5cecbc0864565ea4`). 152 scores, 104/104 BA parent reproduites et 48 nouvelles. Aucun fit sur 2022–26.

| Actif / période | LAST | TIME | DURATION | SHORT | DUR-ROT | DUR-LAG | DUR-MAX | DUR-JOINT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51.005 % | 49.358 % | 51.004 % | 52.550 % | 49.674 % | 54.195 % | 50.173 % | 50.173 % |
| BTC 2020–21 | 57.362 % | 58.205 % | 57.016 % | 56.869 % | 57.944 % | 58.027 % | 57.540 % | 57.540 % |
| ETH 2019 | 56.510 % | 54.413 % | 56.118 % | 56.764 % | 53.179 % | 57.000 % | 56.423 % | 54.404 % |
| ETH 2020–21 | 55.271 % | 57.386 % | 57.634 % | 57.220 % | 56.943 % | 56.777 % | 55.228 % | 54.856 % |
| XRP 2019 | 58.100 % | 55.226 % | 55.739 % | 55.799 % | 58.605 % | 58.974 % | 59.065 % | 56.267 % |
| XRP 2020–21 | 56.684 % | 55.832 % | 54.118 % | 55.172 % | 53.042 % | 55.290 % | 56.378 % | 55.998 % |
| LTC 2019 | 53.709 % | 53.971 % | 54.474 % | 55.060 % | 54.459 % | 55.053 % | 55.473 % | 53.356 % |
| LTC 2020–21 | 53.245 % | 52.622 % | 51.151 % | 51.469 % | 54.849 % | 51.944 % | 52.976 % | 51.373 % |

**BTC 2020–21 :** DURATION 57,016 % vs LAST 57,362 %, 50 réparations/59 dégradations, borne appariée −3,339 points ; contre TIME 58,205 %, borne −2,935, et BODY 59,335 %, −4,552. Le rang de durée diffère du rang des fins sur 63/731 origines, de SHORT/ROT/LAG sur 146/149/159. 37 états de code absents du TRAIN sur 731 origines (occurrences, non 37 catégories) ; effet non nul sur les signatures mais sans signal transporté. Le vote MAX par durée diffère du vote MAX par fin sur 32 dates, DUR-MAX et DUR-JOINT donnent les mêmes décisions BTC (mêmes réparations/dégradations et zéro différence appariée vérifiée dans les agrégats de comparaison). DUR-LAG atteint 58,027 %, borne −1,743 vs LAST : le témoin retardé est meilleur que le candidat. 2019 DURATION 51,004 % contre LAST 51,005 %, DUR-LAG 54,195 %, borne −0,089.

**Autres actifs :** ETH récent DURATION 57,634 % mais borne −0,163 LAST, PEER-SIGN 57,646 %. XRP 2019 DUR-MAX 59,065 % mais borne −1,302 LAST ; récent 56,378 % vs LAST 56,684 %. LTC récent DUR-ROT 54,849 % mais borne −0,922 LAST. Aucun des 48 nouveaux scores n'a une borne strictement positive vs LAST. Le seul fait de changer les poids, ou de trouver des écarts aux codes parent, n'établit pas une information exploitable. Aucune promotion ni retouche ; conserver BODY comme témoin non transporté, pas comme vainqueur confirmé. [Code](run.py) · [Agrégats](metrics.json).
