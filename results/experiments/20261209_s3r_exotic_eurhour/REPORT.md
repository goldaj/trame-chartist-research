# H1-796 EURHOUR · Même bitcoin, signe parfois opposé

Sur une semaine Bitstamp contrôlée **heure par heure**, BTC/EUR et BTC/USD bougent en sens strictement opposé dans **38 heures sur 167 (22,75 %)**. Le week-end UTC de ce seul échantillon : **39,58 %** (19/48), contre **15,97 %** en semaine (19/119). La monnaie ne suffit pas à expliquer cet écart : les deux paires ont des échanges et des prix de dernière transaction propres.

| Repère | Semaine UTC | Week-end UTC |
|---|---:|---:|
| Heures de rendement | 119 | 48 |
| Signe égal | 83,19 % | 60,42 % |
| Variation absolue horaire médiane BTC/USD | 21,10 pb | 14,90 pb |
| Variation absolue horaire médiane du rapport de clôtures USD/EUR implicite | 11,75 pb | 13,95 pb |

Le rapport médian implicite est plus mobile le week-end alors que le retour USD est plus faible. Ce n'est ni un taux de change officiel ni une opportunité : une dernière transaction BTC/EUR n'est pas forcément simultanée à la dernière BTC/USD. Un seul cycle hebdomadaire, donc pas de conclusion sur un effet week-end généralisable. Les heures de réception historiques ne sont pas attestées.

**Point de vérification des données.** Du 7 janvier 00:00 UTC inclus au 14 janvier 00:00 exclu (ouvertures) : 168 heures sans trou, UTC confirmé par comparaison USD à l'heure de clôture (+1 h). **168/168 clôtures et extrêmes**, et volumes, concordent avec le cache USD ; **six ouvertures** diffèrent au seuil absolu 10⁻⁸. Ne pas fusionner silencieusement les ouvertures de ces deux versions dans une grammaire qui en dépend. La [doc de l'API Bitstamp](https://www.bitstamp.net/api/#tag/Market-info/operation/GetOHLCData) indique que `end` l'emporte lorsque les deux bornes sont données. La première requête, à 180 barres, rapporte 11 heures plus anciennes par paire. La relance à 169 avec `end` seul couvre la fenêtre et la bougie exacte de borne droite ; cette dernière est exclue.

Sources : `https://www.bitstamp.net/api/v2/ohlc/{btcusd,btceur}/` avec `step=3600&limit=180&start=1546819200&end=1547424000&exclude_current_candle=true`, puis `step=3600&limit=169&end=1547424000&exclude_current_candle=true`. 91 249 octets au cumul. Deux exécutions identiques via `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/eurhour_h1_796.py exotic796 exotic796/a.json`. Quatre réponses, SHA et contrôle du cache dans les métriques. Aucune série brute republiée, aucun calcul de prévision, réserve 2022–26 fermée.

[Protocole](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Script](../../../research/token_grammar/eurhour_h1_796.py).
