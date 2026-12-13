# VALID · Affine et BITGAIN corrigent deux erreurs en commun, mais ne franchissent pas le plateau

**43 800 origines** appariées, dates, classes, CUT et seuils identiques bit à bit. Aucun nouvel ajustement : bras principal long des deux expériences. Les deux modèles corrigent chacun **45** erreurs et en ajoutent **40**. Parmi ces décisions, seulement **2 corrections et 3 dégradations** sont communes.

| Règle déterministe | Corrections / dégradations | Précision équilibrée | IC95 % écart à CUT, points |
|---|---:|---:|---:|
| CUT | — | 55,714 % | — |
| AFFINEBREAKH | 45 / 40 | 55,726 % | [−0,036 ; +0,057] |
| BITGAIN | 45 / 40 | 55,726 % | [−0,026 ; +0,052] |
| Basculer si l’un des deux bascule | 88 / 77 | 55,739 % | [−0,029 ; +0,079] |
| Basculer si les deux basculent | 2 / 3 | 55,712 % | [−0,012 ; +0,007] |

L’union des réparations compte 44 erreurs de chaque classe ; les dégradations se répartissent 38/39. La diversité des cas existe : **88 corrections distinctes sur 90** si on ne déduplique pas les comptes individuels. Elle ne suffit pas : même un arbitre qui récupère ces 88 réparations sans aucun dégât plafonnerait à **55,915 %**. Le léger avantage brut OR n’est pas établi ; le consensus strict n’isole pas les bons cas. Ce n’est ni une mesure d’indépendance des sources ni une raison de rechercher à nouveau un seuil sur ce lot.

[Protocole avant calcul](PROTOCOL.md) · [Code](coverage.py). IC par blocs du mois d’origine UTC, deux sorties identiques. Aucun fit, prix ou prévision individuelle publiée, réserve fermée.
