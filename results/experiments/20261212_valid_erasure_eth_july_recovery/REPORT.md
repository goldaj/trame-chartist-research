# J+1 : ETH juillet récupéré, 32 jours de plus mais pas de gain

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). L’[archive horaire Binance Vision de juillet 2021](https://data.binance.vision/data/spot/monthly/klines/ETHUSDT/1h/ETHUSDT-1h-2021-07.zip) comporte bien 744 bougies continues et sa somme officielle correspond : `7048eb9eec2a091a3550f16870b93165eb21885ba6e217dac28682aebf248241`. Une omission du cache et non une absence de cotation constatée. Le cache initial n’a pas été modifié. Les deux gels sont inchangés.

| Version de l’entrée, 183 jours | Jours couverts | Précision équilibrée | Brier | Corrections / erreurs nouvelles vs TWIN |
|---|---:|---:|---:|---:|
| TWIN | — | 54,809 % | 0,250069 | — |
| Cache initial | 147 (80,33 %) | 57,081 % | 0,248999 | 9 / 5 |
| ETH juillet réintégré | 179 (97,81 %) | **57,039 %** | 0,249691 | 10 / 6 |

Les nouvelles dates sont 30 en juillet et 2 en août. Sur elles, une décision est corrigée et une autre dégradée. Sur les **147 jours déjà couverts**, ni décision ni probabilité ne change à la tolérance 1e−12. Les 1 173 anciennes frontières restent présentes ; le parseur pose 237 frontières de plus et un ancien token change sans modifier les agrégats des 147 jours. Les quatre jours encore incomplets conservent TWIN.

L’écart contre TWIN reste **+2,231 points**, IC apparié mensuel 95 % **−1,783 à +6,156** ; par rapport au cache initial, **−0,042 point**, IC **−0,419 à +0,018**. La couverture augmente, le score non. Le pilote initial de 60,583 % sur 147 journées est reproduit, mais **le seuil n’est toujours pas confirmé** et ce rejeu n’est pas indépendant.

Dépendances : scripts `source_input.py`, `duration_input.py`, `daily_input.py`, `twin_input.py` et `point_input.py` du [rejeu point par point](../20261212_valid_erasure_frozen_pointwise/REPORT.md), plus `fallback_input.py` du [repli complet](../20261212_valid_erasure_full_cohort_fallback/check.py). Utiliser `python check.py GEL_TWIN GEL_CANDIDAT DOSSIER_ARCHIVE_JUILLET DOSSIER_ETH_INITIAL` depuis le cache. Préfixes, minuit UTC et garde de disponibilité testés. Agrégats Binance Vision CC BY-NC-SA 4.0, [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Aucun prix, modèle ni décision par cas publié, aucune réserve ouverte.
