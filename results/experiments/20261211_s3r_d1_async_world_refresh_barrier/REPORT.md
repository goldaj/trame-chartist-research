# D1-1199 · Barrière de fraîcheur à deux échelles du même BTC

[Protocole](PROTOCOL.md) · [Code partagé](../../../research/token_grammar/async_world_refresh_barrier_h1_1300.py). Port [H1-1300](../20261211_s3r_exotic_async_world_refresh_barrier/REPORT.md), sans nouvelle règle canonique. Journées UTC complètes indexées à leur clôture, fin des entrées à t−2 jours, embargo 20 jours, précontrôle de minuit et deux calculs identiques.

- **52,861 % contre 54,521 % pour TWIN**, Δ −1,660 point ; IC95 % apparié [−3,338;+0,030] points. Brier 0,247990 contre 0,247736. 338 décisions changées (18,51 %), sans gain.
- 500 fermetures à barrière, 609 à la cadence lente, 393 communes sur une union de 716 (54,89 %). La cadence lente sans barrière atteint 54,360 %, âges seuls pour la barrière 54,182 %, fusion à chaque instant sans barrière 53,504 %. Pas de promotion.
- Ce sont deux échelles d'un seul marché, pas un test macro ou multi-actifs. La réserve reste fermée.

[Métriques](metrics.json).
