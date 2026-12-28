# J+1 · surprise de la transition déjà résolue du token monde

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/1f4caa5b5cef9045ef73a6ad26c4d623dd8c9718/results/experiments/20261228_world_d1_resolved_joint_token_surprise/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).

88 évaluations, 16 SHA, 512 fixtures monde vide/uniforme ; quatre actifs, 330/695 TRAIN pour 365/731 DEV. À l'origine t, le token monde de quatre signes est connu. Les probabilités de transition ont été estimées sur les 30 arrivées au plus t−1. Les signes de rapports de probabilités sont calculés par produits croisés exacts. C'est l'innovation d'un token résolu, et non une prévision qui lit t+1.

| Cible | DEV | LAST | COUNT | COND-CHANGE | Borne vs COUNT | LAG2-CHANGE | JOINT |
|---|---|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 53,465 | -1,413 | 53,498 | 50,774 |
| ETH | 2019 | 56,510 | 53,396 | 55,374 | -0,943 | 53,376 | 50,690 |
| XRP | 2019 | 58,100 | 56,689 | 56,463 | -2,218 | 56,199 | 56,373 |
| LTC | 2019 | 53,709 | 54,332 | 52,538 | -4,670 | 53,896 | 54,865 |
| BTC | 2020–21 | 57,362 | 59,011 | 59,507 | -1,995 | 58,370 | 58,836 |
| ETH | 2020–21 | 55,271 | 55,506 | 56,252 | -0,801 | 54,899 | 57,372 |
| XRP | 2020–21 | 56,684 | 57,029 | 57,319 | -1,141 | 56,082 | 58,414 |
| LTC | 2020–21 | 53,245 | 51,533 | 52,712 | -0,516 | 52,413 | 53,178 |

Pour BTC 2020–21, COND-CHANGE atteint **59,507 %**, +0,496 point contre COUNT 59,011 %, 51 réparations/49 dégradations (deux réponses nettes), 100 bascules, borne −1,995 point. Il dépasse nettement le témoin périmé STALE-CHANGE (49,481 %, borne +6,549), mais pas COUNT ni LAG2-CHANGE avec borne positive. Le code COND-CHANGE diffère de LAG2-CHANGE sur 107/731 jours, et de son propre retard sur 329. Conditionnel conjoint/witness indépendant diffèrent encore, mais JOINT est sous COUNT. En 2019 COND-CHANGE 53,465 %, gain descriptif face à COUNT mais borne −1,413 ; LAG2-CHANGE 53,498 %, borne +0,249 face à COUNT, donc le délai exact n'est pas isolé. Ne pas choisir ce témoin après calcul.

ETH JOINT 57,372 %, borne −0,243 face à COUNT ; XRP JOINT 58,414 %, borne −0,545. LTC STALE-JOINT et LAG2-JOINT localement au-dessus de COUNT, pas de signal spécifique de transition fraîche. Aucun gain robuste ni indépendance des cibles. Le code de surprise est réellement variable, mais le mécanisme ne justifie pas un changement de référence.

Ne pas retuner les 30 jours ni la règle des pseudo-comptes sur ces dates. CUT/TWIN descriptifs, vecteurs non appariés ; réserve 2022–26 fermée, aucun prix, poids, prévision par origine ni ordre publié.
