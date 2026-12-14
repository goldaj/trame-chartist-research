# VALID : le flux qui n’explique pas le prix ne sait pas mieux sélectionner les corrections

Sur **26 213 heures / 1 074 jours** appariés, le routeur voit le menu complet (235/209 voix dédupliquées en TRAIN) et peut changer à chaque origine. Le résidu du flux est appris sans cibles de direction en TRAIN. Rendement, variation absolue et volume n'expliquent que 10,24 % / 17,29 % de la variance de l'imbalance dans ce même TRAIN.

| Précision équilibrée | H+1 | J+1 |
|---|---:|---:|
| Repère CUT/TWIN | 55,949 % | 55,179 % |
| Routeur sans ces variables | 55,973 % | 55,179 % |
| + prix / amplitude / volume | 55,960 % | 51,217 % |
| + flux brut sur ce témoin | 55,964 % | 52,147 % |
| + flux résiduel non tronqué | 55,964 % | 52,026 % |
| + flux résiduel tronqué | 55,967 % | 52,295 % |

La troncature produit **25 réparations / 21 dommages** H+1, IC95 % du gain contre CUT [−0,034 ; +0,071] point. À J+1, 167 réparations / 179 dommages, IC [−5,585 ; −0,379] points. L'ajout dégrade le Brier H+1 face au routeur sans variables externes (0,247740 vs 0,246950). Aucun bras retenu.

Résidu non tronqué + témoins et flux brut + témoins engendrent le même espace linéaire : le contrôle reconstruit le flux à moins de 10⁻¹². Toute différence entre ces deux bras ne crée donc pas une nouvelle donnée ; l'échelle et la pénalisation changent. La troncature, elle, est non linéaire mais ne sauve pas ce test. Les taux takers ne révèlent pas un flux net de capitaux.

Trois fixtures UTC passées, Binance spot, 53 ZIP authentifiés et empreintes dans [metrics.json](metrics.json), dernière clôture utile une heure avant l’origine. Reproduction `python replay.py RACINE REGISTRE.json CARTE_NATIFS.json ARCHIVES_BINANCE`, avec la [carte déjà reconstruite](../20261214_valid_full_menu_sparse_router/REPORT.md). Aucun test sur la réserve.
