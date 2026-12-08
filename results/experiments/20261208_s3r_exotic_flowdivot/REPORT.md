# H1-692 FLOWDIVOT — le flux Binance contredit le corps Bitstamp

[Protocole](PROTOCOL.md) gelé avant l'essai (df4dda949cbba76f26cf465ec5e7f8f33acecaeb). Une frontière s’émet après deux désaccords consécutifs du signe du flux initiateur Binance avec le corps Bitstamp. Seuils : 5 % d’imbalance et 10 % du ratio corps/amplitude. La lettre immédiatement suivante ne peut résoudre le désaccord que si elle est déjà close. Ne pas assimiler cette variable à une mesure d’arbitrage : BTC/USD et BTC/USDT ont des unités et places distinctes. Les seize H1 s’arrêtent une heure avant l’origine ; une heure supplémentaire n’est lue que pour le témoin retardé, sur support identique. 53 archives Binance vérifiées, `load_flows` validé, cohortes et empreintes dans [les métriques](metrics.json).

| Variante | Sur les 36 611 heures appariées ajustables | Sur 43 800 origines | Corrections / dégradations vs CUT |
|---|---:|---:|---:|
| base | 56,143 % | 55,714 % | 0 / 0 |
| cross | 56,156 % | 55,727 % | 363 / 360 |
| delay | 56,067 % | 55,652 % | 294 / 322 |
| fixed | 56,077 % | 55,660 % | 303 / 327 |
| margins | 56,142 % | 55,715 % | 254 / 255 |
| price | 56,145 % | 55,718 % | 266 / 267 |

**Pas de gain établi.** 56,156 % vs CUT 56,143 % sur le même support, +0,013 point avec IC mensuel apparié [−0,154 ; +0,171]. Sur le panel complet, 55,727 % vs 55,714 % avec repli CUT. Sur le support commun, le Brier du candidat (0,24511037) est pratiquement celui des marges (0,24511047), et les contrôles ne permettent pas d'attribuer le petit écart aux frontières de flux. 11 956 fenêtres ajustables portent au moins une coupe. Les 723 décisions différentes se partagent en 363 corrections et 360 dégradations.

Fixture : mêmes signes disponibles, mais mettre deux oppositions côte à côte ferme là où l'alternance ne ferme pas. Une coupe ou résolution déjà émise ne change pas si l’on prolonge le scan ; mutation des barres futures sans effet. Ridge résiduel mensuel, 20 h d’embargo et 720 TRAIN minimum, deux replays privés exacts en 6,62 s total à un thread.

```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/flowdivot_h1.py exotic692/a
```

Pas de réserve 2022–26, pas de prix/prévision par cas publiée ni d’intervention de marché.
