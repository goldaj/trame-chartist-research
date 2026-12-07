# D1-116 · ETHPHASE-D1

**54,67 %** avec le couplage des signes horaires ETH/BTC et BTC/USD, contre **54,52 %** pour TWIN, écart +0,15 point (IC apparié mensuel 95 % [−0,25 ; +0,60]). Seulement 5 des 20 mois ajustables devant TWIN. Le témoin sans couplage fait 54,72 %, celui décalé d'une journée 54,45 %. Brier du candidat 0,247672, contre 0,247736 pour TWIN.

697 origines appariées, 588 effectivement ajustables ; 13 décisions changent sur 1 826 (0,73 % de masse équilibrée), trop peu pour combler 15,48 points sur cette cohorte, même toutes corrigées. Les 24 archives horaires Binance ETH/BTC sont celles déjà vérifiées et [épinglées](../../../research/s3r_exotic/ethphase_pins.json) par H1-190, mais la cible quotidienne de Bitstamp est distincte. Fixtures des marges identiques et associations opposées, trou et futur ; référence TWIN et replay bit à bit. Aucun gain promu, aucune réserve ouverte ni donnée individuelle publiée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_116_ETHPHASE.md) · [Code](../../../research/s3r_d1/ethphase.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.ethphase --private ethphase_sources --out daily116`. Reconstituer auparavant TWIN D1-38 et le cache H1-190.
