# VALID · Le Brent au comptant et le proxy future ne sont pas interchangeables

Sur 2017–2021, [FRED/EIA Brent spot Europe](https://fred.stlouisfed.org/series/DCOILBRENTEU) et [BZ=F](../20261211_world_gold_brent_spx_ohlc/REPORT.md) partagent 1 245 dates, mais 28 n’existent que côté spot et 14 seulement côté proxy. On ne compare que les **1 205 paires de dates adjacentes dans les deux séries**, sans remplissage.

- **229 signes strictement opposés (19,00 %)**, indépendamment des égalités.
- **299 tokens différents (24,81 %)** avec une bande neutre de ±0,1 %.
- Oppositions strictes : **29,34 %** en 2017 et **7,14 %** en 2021. Ne pas traiter la différence comme fixe dans le temps.

Contrairement aux [deux flux S&P](../20261211_valid_spx_cross_feed/REPORT.md), ce n’est pas le même signal même au niveau du signe. Comparaison par dates d’observation, **pas** des heures d’exécution ou de diffusion ; la divergence ne peut être attribuée au roulement plutôt qu’à l’horodatage, au contrat ou à la collecte. Pas de jointure causale, ajustement ou score. Deux rejeux identiques, [code](compare.py) et [agrégats/SHA](metrics.json), sans prix publié.
