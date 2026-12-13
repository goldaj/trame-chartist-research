# H1 · La bande terminale bouge avant le signe du flux

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py) · [Schéma source Binance](https://github.com/binance/binance-public-data#trades). Rejeu sur **24 heures**, **1 305 209 exécutions** qualifiées du même jour Binance spot BTC/USDT. Empreinte, IDs, ordre chronologique et conservation décimale vérifiés. Les exécutions exactement à la coupure simulée (y compris les ex aequo) sont retirées.

| Garde de fin | Volume retiré | Exécutions retirées | Signe flux changé /24 | Bande terminale changée /24 | Signe prix changé /24 |
|---|---:|---:|---:|---:|---:|
| 1 s | 0,015 % | 356 | 0 | 0 | 0 |
| 5 s | 0,289 % | 1 798 | 0 | 1 | 0 |
| 60 s | 1,658 % | 17 716 | 1 | 10 | 0 |

Aucun premier paquet de visite de bande n'a changé dans ce lot, même à 60 s. La part horaire de volume hors bande terminale reste autour de **83,4 %** (83,41 % sans garde et 83,59 % avec une minute). Elle ne se compare pas directement aux 39,43 % à la minute : l'origine, la durée et la dispersion du prix diffèrent.

**Décision.** Les premiers passages sont plus stables que le palier terminal sous ce retrait de la queue, **sur cette seule journée**. Cette garde n’observe pas le délai de réception et ne valide pas 1, 5 ou 60 secondes comme délai réel. Avant tout fit H+1, répliquer sur des journées présélectionnées et garder les mêmes cibles Bitstamp et le même support. Aucun prix, cas, score directionnel ou réserve publiés.
