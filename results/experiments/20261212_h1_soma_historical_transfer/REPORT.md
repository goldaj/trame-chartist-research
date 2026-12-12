# Couverture des prêts de titres SOMA en 2017–2021

[Protocole](PROTOCOL.md) · [Code](check.py) · `python check.py <dossier-cache>`. Les six fenêtres de la [Markets API](https://markets.newyorkfed.org/static/docs/markets-api.html) donnent cinq enchères ordinaires chacune, toutes admissibles selon l'horloge conservatrice. Aucune valeur BTC lue.

| Début | Admissibles | Rationnement constaté | Taux du refus partiellement ou totalement inconnu | Refus maximal de la semaine | SHA-256 de la réponse |
|---|---:|---:|---:|---:|---|
| 2017-02-06 | 5 | 3 | 0 | 1.1697 % | `449d1f2e0ea714e9d6ab44cacda9d81bbf6c0e4afa985a5a9a6e37cf19f62cd2` |
| 2018-02-05 | 5 | 5 | 0 | 8.5003 % | `ba4b14443f1c141067cc78ea9e0917f916c0d84e42c6915769468d29f6017a89` |
| 2019-02-04 | 5 | 3 | 1 | 1.4449 % | `98f4eed51f126bd6f1ddc3189680b92dce0e28a960c799c4d37820977752e023` |
| 2020-02-03 | 5 | 5 | 2 | 3.8981 % | `09bead0e9b4a4165dd2b6841b9abd4bdbd98f177a39fa18d31b86e36b58650e0` |
| 2020-03-16 | 5 | 5 | 0 | 1.1554 % | `bca674d332a525578a99ee6ed51f00f63d597664bf3aa29800b063976299eb65` |
| 2021-02-01 | 5 | 4 | 3 | 1.4820 % | `0e8bd37564eb0b5115e6a7b7effc7f868f67b9f2a22fd1daed564aa48984fc98` |

**25/30** dates avec rationnement, **6/30** avec du nominal non servi de taux inconnu. Traiter ce cas comme un masque, pas comme un zéro. Les 30 nouvelles dates donnent au plus 240 origines horaires nominales (8 par annonce), qui ne sont pas 240 événements ; avec les [8](../20261212_world_nyfed_auction_clock/REPORT.md) et [9](../20261212_h1_nyfed_winter_clock_transfer/REPORT.md) dates antérieures non chevauchantes, le noyau commun est de 47 dates, soit 376 heures maximum avant jointures. Les semaines sont espacées et non représentatives d'une couverture annuelle : pour un vrai pilote, récupérer des blocs contigus, geler échantillon et carte des témoins, puis tester le coût, la quantité et l'état inconnu séparément. La disponibilité historique de l'archive ne démontre ni l'heure exacte de réception ni un gain de prévision. Réserve fermée.
