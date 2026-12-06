# D1-101 · ETHLEAD

**La paire ETH/BTC ne bat pas TWIN pour le signe du BTC le jour suivant.** Sur 1 826 clôtures, 53,15 % contre 54,52 %, soit −1,37 point (IC apparié mensuel 95 % [−2,75 ; −0,04]). Aucune année devant TWIN, 189 décisions changent. Les mêmes champs sur BTC/USD atteignent 53,35 %, la paire retardée d'un jour 53,57 %. Sur les 1 461 origines ajustables, 52,35 % contre 54,01 % ; Brier général 0,248178 contre 0,247736.

[API OHLC primaire Bitstamp](https://www.bitstamp.net/api/), paire spot **ETH/BTC réellement cotée**. 1599 bougies valides, aucune en 2016, 138 en 2017, années 2018–21 complètes. Parmi 1 597 cibles avec la paire observable pour le diagnostic descriptif, 866 directions concordent (54,23 %). Ce diagnostic ne sert pas au modèle. Chaque entrée prédictive ferme au moins un jour avant l'origine. Fixtures de trou, unités et futur, replay bit à bit. Aucun gain promu, aucune réserve ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_101_ETHLEAD.md) · [Code](../../../research/s3r_d1/ethlead.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.ethlead --private ethlead_sources --out daily101`. Reconstituer auparavant TWIN D1-38 ; première collecte avec `--fetch`.
