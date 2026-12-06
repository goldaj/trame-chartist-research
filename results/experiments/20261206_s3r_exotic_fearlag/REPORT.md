# H1-172 · FEARLAG

**Le VIX retardé ne bat pas CUT en direction horaire.** Sur 43 800 origines, **55,695 %** contre **55,714 %** (−0,019 point ; IC apparié mensuel 95 % [−0,049 ; +0,011]), une année devant CUT et 74 décisions modifiées. L'amplitude du BTC sur les mêmes jours donne 55,691 % ; VIX plus ancien 55,682 %. Le Brier du candidat et de CUT est 0,245642 à six décimales.

La [source primaire Cboe](https://www.cboe.com/tradable-products/vix/vix-historical-data) fournit 1 763 dates entre le 2 janvier 2015 et le 31 décembre 2021 ; 1763 jointures avec les clôtures BTC. Le CSV filtré privé est épinglé par SHA-256. Le délai conservateur jusqu'à D+3 UTC ne garantit pas que les données archivées aujourd'hui reproduisent la version publiée à l'époque. Fixtures de frontière et données futures, replay bit à bit. Aucun gain promu, aucun ordre, aucune réserve ni détail individuel publié.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_172_FEARLAG.md) · [Collecte bornée](../../../research/s3r_exotic/vix_source.py) · [Code](../../../research/s3r_exotic/fearlag.py) · [Agrégats et empreintes](metrics.json). Commandes : `python -m research.s3r_exotic.vix_source --out macro_sources/vix_2015_2021.csv` puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.fearlag --out exotic172`. Reconstituer auparavant CUT H1-54.
