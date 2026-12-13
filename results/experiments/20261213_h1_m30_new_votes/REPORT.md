# H+1 — M30 produit de nouveaux votes, mais la majorité des corrections se retrouvent sans couplage

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Essai initial M30](../20261213_h1_joint_m30_pre2017/REPORT.md)

**8 784 heures de 2016**, toutes alignées ; CUT local **58,851 %**. Un nouveau vote contredit simultanément CUT et RANGS avec leurs seuils natifs. On compte corrections et dommages de l'application automatique du nouveau vote, pas seulement la quantité de cas corrigibles après coup.

| Porte | Joint, corrections / dommages | Marges indépendantes | Incrément propre ajouté à CUT | Corrections communes joint et indépendant |
|---|---:|---:|---:|---:|
| Toutes les heures | 660 / 759 | 710 / 831 | 50 / 53 | 594 |
| CUT faible | 136 / 146 | 141 / 140 | 49 / 53 | 127 |
| RANGS fort | 544 / 597 | 582 / 664 | 36 / 31 | 493 |
| Intersection | 98 / 90 | 95 / 91 | 35 / 31 | 91 |

Sous l'intersection, les 101 corrections de l'ancien menu plafonnent à **59,9967 %**, juste sous 60 % sur **ce seul lot**. En ajoutant rétrospectivement les corrections jointes, le plafond monte à **61,1044 %**, mais le flux de nouveaux votes joint n'apporte réellement que **+0,071 point** à CUT s'il est appliqué seul dans cette porte, et aucun avantage confirmé. Au total, **90 %** de ses nouvelles corrections sont déjà proposées par le témoin indépendant (594/660), lequel a plus de nouveaux votes utiles mais aussi plus de dommages. Le couplage ne fournit pas une nouvelle donnée : il change l'apprentissage à entrées égales. Ne pas prendre 2016 comme confirmation ni choisir une porte sur ces résultats. Aucun ajustement nouveau, deux répliques internes exactes, réserve fermée.