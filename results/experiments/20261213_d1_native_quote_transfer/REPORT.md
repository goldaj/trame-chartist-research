# D1 · Le transfert dépend du sens et la devise change la cible

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py) · [Empreintes et agrégats](metrics.json). Trois marchés spot Binance sur le **même lot** : 68 origines TRAIN et 132 origines d'évaluation. Les 36 archives passent le contrôle d'empreinte. Chaque paire présente quatre bougies de durée irrégulière (février, avril, août, décembre). Le premier contrôle strict les a identifiées ; elles sont traitées comme lacunes, sans réparation ni interpolation. Journées complètes et historique contigu imposés sur les trois paires. Mutation du prix de minuit sans changement des champs arrêtés à 23 h UTC ; précontrôle UTC réussi.

| Cible native | Indicateurs locaux | Grammaire locale | Grammaire transférée | Source du transfert |
|---|---:|---:|---:|---|
| BTC/USDT | 52,987 % | 51,425 % | 49,265 % | ETH/USDT |
| ETH/USDT | 54,596 % | 49,173 % | 55,423 % | BTC/USDT |
| ETH/BTC | 48,194 % | 45,972 % | 49,722 % | BTC/USDT |

ETH/USDT et ETH/BTC ont des signes différents **36 jours sur 132 (27,27 %)**. Le transfert BTC/USDT → ETH/USDT gagne +0,827 point brut vs indicateurs locaux, mais IC descriptif **[−2,740 ; +5,371]** et Brier pire (0,248467 vs 0,247535). En sens inverse, la baisse est de 3,72 points en score ponctuel. Aucun transfert confirmé ; les trois séries ne constituent pas trois preuves indépendantes. Les indicateurs incluent un RSI14 à fenêtre simple, pas une reproduction du système de trading. Ce lot de cotations natives ne modifie pas TWIN en BTC/USD. Aucune réserve ni cas individuel publié.
