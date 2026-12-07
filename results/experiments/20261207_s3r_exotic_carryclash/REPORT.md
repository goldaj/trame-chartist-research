# H1-184 · CARRYCLASH

**55,677 %** pour les signes du taux de financement réglé et du prix spot appariés, contre **55,714 %** pour CUT (IC apparié mensuel 95 % de l'écart [−0,070 ; −0,006] point). Six des 22 mois ajustables devant CUT. Les signes séparés donnent 55,677 %, les taux retardés 55,690 %. Les quatre variantes ont un Brier de 0,245642 à six décimales.

Sur 17 445 heures ayant toutes les sources, 16 080 sont ajustables par l'overlay : 55,177 % contre 55,277 % pour CUT sur ce sous-ensemble descriptif. 74 décisions changent sur la cohorte officielle de 43 800 origines, 0,170 % de masse équilibrée. La source dérivée Binance BTCUSDT est distincte de la cible spot Bitstamp BTC/USD. Fixtures de signe apparié, symétrie des marges, trou et délai causal de deux heures ; replay bit à bit. Aucun gain promu, aucune réserve ni sortie individuelle publiée.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_184_CARRYCLASH.md) · [Code](../../../research/s3r_exotic/carryclash.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.carryclash --private funding_sources --out exotic184`. Reconstituer auparavant CUT H1-54 et le cache de financement D1-80.
