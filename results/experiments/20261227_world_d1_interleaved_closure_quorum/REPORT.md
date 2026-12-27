# Quorum de fermetures des grammaires inter-actifs J+1

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/0b957a556ef5ea607c913d7b1b0d2ff919125c0a/results/experiments/20261227_world_d1_interleaved_closure_quorum/PROTOCOL.md). Seize SHA vérifiés, 8194 fixtures de préfixe et contrôles exacts du prior PASS. 72 ajustements, 9 bras ×4 cibles ×2 fenêtres. Même support 356/365 (TRAIN/DEV2019), 721/731 (TRAIN/DEV2020–21), aucune réserve. Quatre cours distincts ; ce n'est pas une hypothèse d'indépendance.

| Cible | TEST | LAST | COUNT | CLOSE | LAG | OWN-CLOSE | JOINT | JOINT-FLAT | SWAP | FIX2 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51.005 | 51.968 | 46.917 | 47.914 | 49.596 | 48.512 | 48.512 | 50.122 | 51.005 |
| ETH | 2019 | 56.510 | 53.396 | 56.510 | 54.454 | 46.418 | 55.196 | 55.196 | 49.348 | 54.627 |
| XRP | 2019 | 58.100 | 56.689 | 54.864 | 51.674 | 52.549 | 52.941 | 52.941 | 50.649 | 58.100 |
| LTC | 2019 | 53.709 | 53.724 | 51.291 | 51.674 | 52.305 | 53.048 | 53.566 | 52.462 | 53.709 |
| BTC | 2020–21 | 57.362 | 59.011 | 55.912 | 53.569 | 55.529 | 52.042 | 52.042 | 53.289 | 57.362 |
| ETH | 2020–21 | 55.271 | 55.506 | 50.363 | 53.930 | 53.972 | 54.636 | 54.636 | 54.002 | 55.271 |
| XRP | 2020–21 | 56.684 | 57.538 | 54.915 | 52.985 | 55.895 | 58.041 | 58.041 | 56.684 | 56.684 |
| LTC | 2020–21 | 53.245 | 51.533 | 53.245 | 51.876 | 51.115 | 50.582 | 50.582 | 48.996 | 53.245 |

## Interprétation

- BTC 2020/21 COUNT 59,011 % reproduit le même score que lot125, borne descriptive contre LAST +0,725 pp. Mêmes unités et même famille, ce n'est pas un résultat indépendant. CLOSE 55,912 (borne vs COUNT −5,958 pp), OWN-CLOSE 55,529, JOINT52,042 (borne vs COUNT −10,480). BTC2019 aucun bras de fermeture ne dépasse COUNT ni LAST.
- Les fermetures ne sont pas constantes : BTC 2020/21 les autres actifs ont zéro/une/deux/trois fermetures simultanées 225/266/182/58 origines. Le quotient légal q×20 est entièrement occupé en TRAIN/TEST BTC sur cette fenêtre. **Un état de synchronisation nouveau et soutenu ne donne pas de gain directionnel.**
- XRP JOINT 58,041 vs LAST56,684, mais borne vs LAST −1,376 et vs COUNT −1,905 pp ; 2019 JOINT perd. Pas de transport ni 60 % confirmé.
- JOINT projeté et JOINT-FLAT de même masse totale A=4 : décisions exactement identiques sur 7 des 8 couples ; LTC2019 8 décisions changées, mais aucun gain confirmé. Prior de projection théoriquement différent, effet empirique direction limité ici. Ne pas retuner les pseudo-comptages. Le témoin FIX2 reproduit LAST sur 7/8, ETH2019 perd. Les comparaisons CLOSE/LAG/SWAP confirment l'absence de gain du calendrier adaptatif.
- Le bénéfice de COUNT dans la fenêtre BTC déjà réutilisée reste la meilleure piste de ce lot et ne se transporte pas en 2019. Aucun nouvel actif, ordre, prix individuel, prévision ou poids publié. Pas de référence TWIN appariée ni promotion.
