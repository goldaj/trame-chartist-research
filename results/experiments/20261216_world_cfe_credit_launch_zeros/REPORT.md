# WORLD — Les premières semaines du crédit CFE manquent, l’IG a ensuite des zéros distincts

| Contrat | Cotation annoncée | Première séance volume et OI positifs dans le CSV |
|---|---|---|
| Haut rendement IBHY | 10/09/2018 | 08/11/2018 : 43 séances au champ vide avant |
| Investment grade IBIG | 08/10/2018 | 09/11/2018 : 23 vides et 1 double zéro avant |

Les dates de cotation sont documentées par [l’annonce IBHY](https://ir.cboe.com/news/news-details/2018/Cboe-Global-Markets-Launches-Cboe-iBoxx-iShares--High-Yield-Corporate-Bond-Index-IBHY-Futures-09-10-2018/default.aspx) et [les spécifications officielles IBHY/IBIG](https://cdn.cboe.com/resources/futures/iboxx-ishares-contract-specs.pdf). Les jours sans chiffres dans l'archive ne prouvent pas une absence de transactions depuis le lancement. Le [document de lancement IBIG](https://cdn.cboe.com/resources/product_update/2018/Cboe-iBoxx-Futures-IBIG-Product-Launch-Notice.pdf) distingue aussi les transactions au settlement et les échéances ; le CSV agrégé ne permet pas de mesurer séparément leurs effets.

En 2020, l’IG a **120 séances à volume et intérêt ouvert nuls**, 7 séances à volume nul avec intérêt positif, et 1 séance à volume positif avec intérêt nul. Sur 253 séances, les deux jambes permettent un ratio volume/OI sur **132** séances, ou **128** si trois éditions d’affilée sont requises. Imposer en plus un volume positif ramènerait ce dernier compte à **116**. En 2021 les mêmes comptes sont **252, 252 et 249** sur 252. Un test croisant HY et IG doit donc isoler le masque de disponibilité de l'information directionnelle : la couverture varie assez pour modifier les périodes utilisées. Aucun prix ou modèle. [Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](results.json).
