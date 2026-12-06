# D1-76 · BLOCKCLOCK

**Ajouter l'état agrégé du réseau Bitcoin ne bat pas TWIN dans ce test.** Sur 1 826 jours, les ratios de blocs, de débit des transactions et de frais en BTC donnent **53,73 % contre 54,52 %** (−0,79 point ; IC apparié mensuel 95 % [−1,87 ; +0,30]). Aucun des cinq plis ne bat TWIN. Sur les 1 461 jours ajustables, 53,02 % contre 54,01 %.

| Variante | Sur 1 826 jours | Sur jours ajustables | Brier global |
|---|---:|---:|---:|
| TWIN seul | 54,52 % | 54,01 % | 0,247736 |
| BLOCKCLOCK activité réseau | 53,73 % | 53,02 % | 0,247750 |
| Même activité retardée de 7 jours de plus | 53,31 % | 52,48 % | 0,248058 |
| Volume et variations du marché au même délai | 53,89 % | 53,32 % | 0,247547 |

Source : [Coin Metrics Community](https://docs.coinmetrics.io/getting-started), requête bornée, **2 555 jours UTC complets** de 2015 au 29 décembre 2021 inclus, 294 562 octets. Agrégats uniquement : aucun prix, adresse ou portefeuille tiré de cette source. Vérification des horloges, du domaine et des empreintes. L'horloge de disponibilité a été retardée de 72 h après la fin de chaque journée, mais les captures sont rétrospectives : ce n'est pas une preuve que les minutes de publication et éventuelles corrections auraient été reproduites en temps réel. Tous les jours avaient de quoi calculer le token ; repli TWIN dans les premiers plis faute de résidus appariés suffisamment anciens. Pas de changement de cible ni de promotion.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_76_BLOCKCLOCK.md) · [Code](../../../research/s3r_d1/blockclock.py) · [Métriques et provenance](metrics.json). Fixtures d’échelle, dates manquantes et causalité passées, double exécution exacte sur la capture épinglée. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.blockclock --private network_sources --out daily76` ; l'option `--fetch` ne sert qu'à constituer la capture. Réserves intactes et prix privés non publiés.
