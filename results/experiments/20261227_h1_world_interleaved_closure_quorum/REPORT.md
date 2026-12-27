# Transfert horaire du quorum des fermetures multi-actifs

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/e0fac3638104bcbf942275225f8e3f64b28b4ab6/results/experiments/20261227_h1_world_interleaved_closure_quorum/PROTOCOL.md), douze empreintes vérifiées, 8194 fixtures préfixe et prior PASS, 1428 TRAIN/1418 DEV 2019 par cible, cinq segments DEV. 27 ajustements, trois cibles. Deux pairs par cible (XRP H1 absent), règles J1 inchangées.

| Cible | LAST | COUNT | CLOSE | LAG | OWN-CLOSE | JOINT | JOINT-FLAT | SWAP | FIX2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 56.846 | 55.594 | 56.846 | 56.846 | 54.712 | 56.447 | 56.447 | 52.816 | 56.846 |
| LTC | 53.737 | 53.737 | 53.737 | 53.737 | 49.934 | 51.186 | 51.186 | 53.737 | 53.737 |
| ETH | 54.882 | 54.528 | 54.882 | 54.882 | 54.882 | 53.461 | 53.461 | 54.882 | 54.882 |

- BTC : CLOSE/CLOSE-LAG/FIX2 exactement LAST, 56,846 %. JOINT 56,447 %, borne vs LAST −1,643 pp, vs COUNT −0,474. OWN-CLOSE 54,712, SWAP 52,816. Aucun ajout ne donne un gain de direction.
- Le quorum pair 0/1/2 varie : BTC 628/564/226 ; toutes 20/20 cellules du quotient q×10 sont occupées en TRAIN et DEV pour les trois cibles. La couverture complète de l'alphabet légal ne suffit donc pas à garantir un gain. Les effectifs par classe peuvent rester limités.
- LTC et ETH, CLOSE/CLOSE-LAG également exactes LAST ; OWN-CLOSE perd LTC et égalité ETH. JOINT-FLAT et JOINT projeté mêmes décisions sur les trois cibles, à masse totale A=4. Lissage seul ne change pas les signes sur ce lot malgré distribution de prior différente.
- Ce transfert ne confirme pas de gain du calendrier des fermetures. J1 COUNT reste un résultat distinct sur données réutilisées. H1 COUNT inférieur à LAST pour BTC et ETH. Pas de transport directionnel, pas de retune, aucune promotion, CUT non apparié, réserve fermée.
