# J+1 · Deux relevés permettent le delta 25, un seul donne un signe certain

Aux relevés fixés du **1er août 2019** et du **1er mars 2020**, les deux ailes entourent delta 25 sur **une échéance par date**, avec trois calls et deux puts admissibles dans chaque cas. Le **milieu** est positif aux deux dates ; la bande acheteur-vendeur **inclut zéro** en août et reste **strictement positive** en mars. Même classification en gardant seulement les cotations des 30 dernières secondes plutôt que 120 s. Empreinte de préfixe 2019 identique au premier audit ; préfixe 2020 reçu sous la limite et sans réception antérieure au timestamp de marché parmi les lignes BTC.

Ça démontre l'intérêt de ne pas confondre milieu et signe garanti, pas une fréquence généralisable ni une prévision. Il faut maintenant éprouver une fenêtre avant l’origine J+1 effective et une couverture plus large. Les [jours gratuits seuls](../20261211_valid_d1_option_sample_ceiling/REPORT.md) restent un banc de qualification. Aucun prix, valeur d’IV, ajustement ou score publié.

`python research/token_grammar/d1_deribit_skew_exact_delta.py` · [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/d1_deribit_skew_exact_delta.py) · [Métriques](metrics.json).
