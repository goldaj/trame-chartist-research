# H1-628 PPIWAITTOKEN — le prix avant la production, horloge témoin identique

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/ppiwaittoken_h1.py) · [Qualification](../20261208_s3r_d1_ppiwaitmask/REPORT.md)

**1 530 heures sur 19 éditions**, 679 en 2020 et 851 en 2021. Le G.17 du mois courant est absent ; seul le dernier G.17 effectivement visible peut entrer dans le token. Le témoin reçoit le PPI précédent, mais exactement à la même origine, sans modification de l'âge ni des autres champs. Retarder et modifier la prochaine édition de G.17 dans une fixture ne change ni état ni valeur avant sa réception. Aucune coannonce chômage exacte connue sur ce masque, sans calendrier de coannonces exhaustif.

| Précision équilibrée sur support identique | Garde +1 h | Stress +2 h |
|---|---:|---:|
| PPI courant | 54,222 % | 54,853 % |
| PPI précédent | 54,306 % | 54,635 % |
| Horloge + ancien G.17 | 54,070 % | 54,360 % |
| CUT | 54,821 % | 55,028 % |

Face à CUT et garde principale, **−0,600 point**, IC mensuel 95 % [−1,384 ; +0,127]. Face au PPI précédent, −0,085 point, IC [−0,456 ; +0,239]. À +2 h, signe nominal inversé devant le témoin (+0,218 point), mais toujours sous CUT et intervalle incluant zéro. Brier principal 0,246942 contre 0,246791 CUT. Les 19 réparations face à CUT n'effacent pas les 28 dégradations à la garde principale. Sur 43 800 origines, 55,693 % contre 55,714 % CUT. Le test ne valide pas non plus la nouvelle information **avant** l'annonce industrielle ; il ne dit rien du cap bref non testable.

Deux replays CPU agrégés et privés exacts. Aucun accès réserve.
