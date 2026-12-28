# Vote monde des décalages directionnels locaux

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/78e74db49e7d8b23e7c55fe4d1a9494337b16aa2/results/experiments/20261228_world_d1_peer_directed_lag_vote/PROTOCOL.md). 6 561 paires synthétiques, invariance affine, échange/renversement, réflexion, dénominateur nul, égalité d'amplitude vérifiés. 16 archives natives SHA256, 331/696 TRAIN, 365/731 DEV, 64 évaluations. Pas de nouvelle série, réserve fermée.

| Actif / fenêtre | LAST | COUNT | ALL | LEAD | REVERSE | SIGN | ACTIVE | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 % | 51,968 % | 48,714 % | 50,790 % | 51,723 % | 50,956 % | 50,660 % | 52,170 % |
| ETH 2019 | 56,510 % | 53,396 % | 53,659 % | 48,731 % | 50,612 % | 47,506 % | 55,061 % | 50,718 % |
| XRP 2019 | 58,100 % | 56,689 % | 56,508 % | 54,216 % | 53,627 % | 54,766 % | 51,448 % | 56,787 % |
| LTC 2019 | 53,709 % | 54,332 % | 53,581 % | 51,614 % | 55,045 % | 50,435 % | 53,919 % | 50,128 % |
| BTC 2020–21 | 57,362 % | 59,011 % | 55,318 % | 55,594 % | 53,513 % | 51,464 % | 54,797 % | 53,902 % |
| ETH 2020–21 | 55,271 % | 55,506 % | 53,089 % | 52,714 % | 55,271 % | 53,709 % | 54,165 % | 54,759 % |
| XRP 2020–21 | 56,684 % | 57,029 % | 55,870 % | 56,256 % | 53,658 % | 56,403 % | 56,076 % | 53,905 % |
| LTC 2020–21 | 53,245 % | 51,533 % | 53,662 % | 52,603 % | 51,077 % | 51,605 % | 52,332 % | 52,802 % |

**BTC récent :** 1 300 sélections de pairs sur 2 193 possibles, actifs sur596/731 jours. LEAD55,594 % contre COUNT59,011 %, −19 bonnes réponses nettes, borne−6,643 points. REVERSE53,513 %, SIGN51,464 %, ALL55,318 %. Les votes LEAD/REVERSE diffèrent sur 731/731 jours ; une partie est mécanique : si trois pairs non nuls sont répartis exhaustivement sans égalité, les deux sommes ont des parités opposées et ne peuvent être égales. Cela n'établit pas une information exploitable. LTC ALL53,662 % contre COUNT51,533 avec borne+0,038 point mais pas contre LAST53,245 (borne−1,939), ni en 2019. Pas de transfert. 

Les corrélations sur 32 retours passés sont des associations, pas une preuve de lead causal de marché. Pas de promotion, TWIN non apparié, aucun 60 % confirmé indépendamment. [Code](run.py) · [Métriques](metrics.json), sans observations individuelles ni tables.
