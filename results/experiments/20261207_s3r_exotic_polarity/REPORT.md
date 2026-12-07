# H1-181 · POLARITY

**55,700 %** pour les divergences prix/flux initiateur Binance, **55,714 %** pour CUT (IC apparié mensuel 95 % de l'écart [−0,037 ; +0,004] point), une année devant la référence. La mesure n'est pas meilleure si l'on apparie le côté initiateur au bon prix plutôt qu'au prix décalé.

| Variante | Précision équilibrée | Brier |
|---|---:|---:|
| CUT gelé | 55,714 % | 0,245642 |
| Divergence alignée | 55,700 % | 0,245645 |
| Divergence avec prix retardé | 55,701 % | 0,245642 |
| Flux et prix moyennés séparément | 55,702 % | 0,245625 |

37 404 origines appariées, 34 204 corrigées par l'overlay sur les 43 800 origines, mais 28 décisions seulement changent (0,064 % de masse équilibrée), trop peu pour viser 60 % en ne changeant que ces décisions. Prix Binance BTC/USDT et cible Bitstamp BTC/USD distincts ; jointure stricte et marge d'une heure avant le point de décision. Vérification du cas où les mêmes marges donnent des divergences opposées, des données manquantes et de la causalité. CUT gelé, replay bit à bit, 53 mois cache épinglés ; aucune réserve, donnée individuelle ou information d'ordre publiée.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_181_POLARITY.md) · [Code](../../../research/s3r_exotic/polarity.py) · [Agrégats et empreintes](metrics.json). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.polarity --private crossvenue02 --out exotic181`. Reconstituer auparavant CUT H1-54 et le cache H1-XV02.
