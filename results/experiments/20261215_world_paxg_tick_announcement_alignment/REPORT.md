# WORLD · Le saut d'égalités PAXG correspond au changement de tick Binance

L’[annonce officielle Binance](https://www.binance.com/en/support/announcement/detail/6925d618ab6b47e2936cc4614eaad64b) indique que l’incrément de **prix** de PAXGUSDT est passé de **0,01 à 1 USDT** le **26 août 2021 à 06:00 UTC**. L’autre ligne PAXGUSDT de la table concerne les quantités, pas le prix. L’avis précise que les ordres anciens conservaient l’ancienne finesse.

| H1 dans les sept jours | Avant | Après |
|---|---:|---:|
| Clôtures en USDT entiers | 7/168 (4,17 %) | 167/168 (99,40 %) |
| OHLC tous entiers | 0/168 | 164/168 |
| Clôtures adjacentes strictement égales | 0/167 | 37/167 (22,16 %) |
| Égalités sans transaction à l’heure cible | 0 | 0 |

Les témoins ±7 jours ne reproduisent pas ce saut : 10/163→7/168 des clôtures entières avant, 167/168→168/168 une semaine après. C’est une corroboration de la règle de cotation dans les archives, pas une preuve que le changement explique tous les résultats du modèle ni qu’il serait toujours en vigueur. Ne plus présenter l'ancienne finesse et la nouvelle comme un support homogène; pour mesurer un effet prédictif distinguer régimes et garder le score original.

[Protocole](PROTOCOL.md) fixé à `a8a78c3aabf87d2750475e2fce6e059df036591f`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `python check.py DOSSIER_PAXG_H1`. Rejette lignes hors cadence et ne compare aucune paire à cheval sur le changement. Aucune réserve ni action de marché.