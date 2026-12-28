# Vote directionnel des pairs : masque d'activation identique

Protocole avant calcul : [5baccc35](https://github.com/goldaj/trame-chartist-research/blob/5baccc35fd9600ae0e893f2a5c32477348de44a2/results/experiments/20261228_world_d1_directed_lag_matched_activation/PROTOCOL.md). Reprise corrective, pas retuning. 64 évaluations, 6 561 fixtures de couples de mots ternaires. 80 vérifications exactes BA/brut des 5 bras repris sur les 8 couples actif/fenêtre contre [lot initial](../20261228_world_d1_peer_directed_lag_vote/REPORT.md). Les 16 hashes natifs et les cohortes sont dans metrics.json. 331/696 TRAIN, 365/731 TEST. Aucun accès 2022–26.

| Actif | Année(s) DEV | LAST | COUNT | ALL | LEAD | REVERSE | MATCH-R | MASK | LAG-MATCH |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 48,714 | 50,790 | 51,723 | 52,252 | 49,811 | 51,621 |
| ETH | 2019 | 56,510 | 53,396 | 53,659 | 48,731 | 50,612 | 52,473 | 56,922 | 53,208 |
| XRP | 2019 | 58,100 | 56,689 | 56,508 | 54,216 | 53,627 | 57,232 | 51,817 | 55,090 |
| LTC | 2019 | 53,709 | 54,332 | 53,581 | 51,614 | 55,045 | 55,383 | 54,752 | 52,650 |
| BTC | 2020–21 | 57,362 | 59,011 | 55,318 | 55,594 | 53,513 | 51,469 | 54,779 | 54,785 |
| ETH | 2020–21 | 55,271 | 55,506 | 53,089 | 52,714 | 55,271 | 57,510 | 54,731 | 52,743 |
| XRP | 2020–21 | 56,684 | 57,029 | 55,870 | 56,256 | 53,658 | 54,582 | 57,347 | 53,869 |
| LTC | 2020–21 | 53,245 | 51,533 | 53,662 | 52,603 | 51,077 | 51,536 | 51,379 | 50,855 |

BA en %, unités identiques. BTC 2020–21 : MATCH-R 51,469 contre COUNT 59,011, borne descriptive -11,469 points, 42+76 réparations et 78+93 dégradations (−53 net). MASK 54,779 et LAG-MATCH 54,785. En 2019, MATCH-R 52,252 contre COUNT 51,968 mais borne -3,560. Aucun transport. ETH MATCH-R récent 57,510 vs COUNT 55,506, borne -0,413, en 2019 52,473 vs 53,396. MASK ETH2019 borne positive vs COUNT mais score proche de LAST, pas de transport.

## Pourquoi le contrôle est nécessaire

Si les trois pairs ont chacun une corrélation non nulle sélectionnée sans égalité de module, leur somme de votes LEAD et REVERSE est répartie en deux groupes dont les cardinalités ont des parités opposées. Les deux votes ne peuvent donc pas être égaux, indépendamment de leur valeur prédictive. Sur BTC récent LEAD/REVERSE diffèrent 731/731 mais LEAD/MATCH-R seulement 293/731, sur le même masque des pairs. 135 jours sans activation LEAD; 170 votes LEAD nuls, 200 MATCH-R nuls (annulation ou non-activation). Quand R=0 le vote MATCH-R peut être nul sur un pair activé, d'où le contrôle MASK. Une activation et un vote non nul ne sont pas la même chose. Cette identité explique une partie de la différence mécanique sans démontrer de causalité de marché. MATCH-R ne corrige pas les erreurs BTC.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python run.py <BTC18-19> <BTC20-21> <ETH18-19> <ETH20-21> <XRP> <LTC>`. Python/NumPy, un thread CPU. Sources Bitstamp historiques déjà qualifiées pour cette recherche non commerciale, aucune archive supplémentaire ni export brut. Aucune preuve de première réception par un système réel, clôtures UTC conventionnelles. Les mêmes périodes DEV ont déjà été explorées, la borne ne vaut pas confirmation. Pas de nouveau seuil, pas de promotion, TWIN non apparié. Réserve fermée.
