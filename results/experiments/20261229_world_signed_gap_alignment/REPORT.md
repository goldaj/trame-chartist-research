# Coïncidence et opposition des signes gap/corps des pairs J+1

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/a59f7bff159dce880f7791fda37e396ff18e6862) · [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 304/304 BA parent identiques, 80 nouveaux scores, **384 évaluations/rejeux**. 16 SHA, 6344 fixtures, 188 préfixes, deux reprises identiques octet pour octet (7,076/6,399 s, SHA-256 `cd86cc7c3b3514e6308c5fc8ff20eab30c6c05032b035994e0c7c68ca9c79268`). Même support et mêmes origines, réserve fermée. Les bras sont des transformations de données existantes, pas une source indépendante de prix.

## Résultat

BTC 2020–21 : OPPOSE-VOTE 57,770 % (48 réparations classe 0 contre 16 dommages de cette classe, 19 réparations classe 1 contre 54 dommages), borne −2,322 points face à LAST. OPPOSE-ROT 57,923 % et OPPOSE-LAG 58,726 % : le témoin retardé reste meilleur nominalement que les signes actuels, néanmoins inférieur à BODY-POS 59,335 % et GAP-LAG 60,080 %. Pour OPPOSE-LAG : 40R/10D classe 0, 6R/31D classe 1, borne −0,698 face à LAST, +0,213 face à COUNT, −2,153 face à BODY. Borne absolue 56,139 %. L'opposition peut déplacer les décisions avec une asymétrie prononcée mais ne crée pas de progression validée. GB-JOINT à 51,454 % montre que la combinaison des deux sommes ne suffit pas.

| Actif / fenêtre | LAST | COUNT | BODY-POS | OPPOSE-VOTE | OPPOSE-ROT | OPPOSE-LAG | b95 OPPOSE-LAG vs LAST |
|---|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019–2019 | 51,005 | 51,651 | 53,032 | 50,189 | 51,220 | 51,569 | -2,705 |
| BTC 2020–2021 | 57,362 | 57,365 | 59,335 | 57,770 | 57,923 | 58,726 | -0,698 |
| ETH 2019–2019 | 56,510 | 52,652 | 56,363 | 57,744 | 55,736 | 51,954 | -7,838 |
| ETH 2020–2021 | 55,271 | 57,356 | 57,164 | 56,294 | 56,114 | 57,938 | 0,007 |
| XRP 2019–2019 | 58,100 | 56,267 | 56,199 | 57,353 | 57,210 | 58,198 | -3,429 |
| XRP 2020–2021 | 56,684 | 55,998 | 54,731 | 55,176 | 55,641 | 55,055 | -3,984 |
| LTC 2019–2019 | 53,709 | 54,557 | 53,649 | 56,119 | 56,652 | 54,992 | -2,695 |
| LTC 2020–2021 | 53,245 | 51,372 | 52,936 | 53,011 | 52,829 | 50,170 | -5,156 |

## Diagnostics et limites

- Sur BTC : au moins un pair en opposition 301/365 puis 596/731 origines, au moins un en accord 300/365 puis 596/731 ; les masques ne sont pas disjoints au niveau du panier. Le code OPPOSE-VOTE diffère de rotation sur 58/123 origines et du retard sur 83/161 ; 25 occurrences inédites OPPOSE-LAG dans la fenêtre récente. 46 vecteurs distincts parmi 48 sur ces deux fenêtres. Support nominal substantiel, mais interventions de classe 1 défavorables.
- 1/80 borne positive face à LAST : ETH OPPOSE-LAG 57,938 % avec borne +0,0068 point, contre COUNT −1,666 et BODY −1,935 : témoin retardé, pas avantage robuste contre les repères. 0/80 bornes positives LAST et COUNT, 0/80 bornes absolues ≥60 %. Aucun candidat à promouvoir. Ne pas sélectionner la fenêtre ou le retard. Recherche suivante : nouvelle information temporelle ou structure de décision non recouverte, avec contrôle du coût d'erreur des deux classes et test de capacité préalable.
