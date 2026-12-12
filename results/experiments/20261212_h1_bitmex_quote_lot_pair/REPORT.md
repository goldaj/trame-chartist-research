# H+1 : l’unité du carnet XBTUSD est différente de part et d’autre du changement de lot

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). Deux fenêtres natives Tardis, 12:00–12:10 UTC, mêmes contrôles et deux horloges. Juin est inédit par rapport à la sonde de minuit ; juillet est réutilisé sans requête.

| Échantillon | Cotations valides | Bid multiple de 100 | Ask multiple de 100 |
|---|---:|---:|---:|
| 1er juin 2021 | 18 568 | 9,87 % | 7,21 % |
| 1er juillet 2021 | 13 810 | 100 % | 100 % |

Dix minutes admises sur dix aux deux dates et aucun délai négatif ou supérieur à cinq secondes dans ces blocs. La rupture des multiples est cohérente avec l’[annonce BitMEX](https://testnet.bitmex.com/blog/the-technical-details-of-our-lot-size-change-on-xbtusd-swap-and-xbt-futures), pas une mesure de liquidité ou d’effet prédictif. **Ne pas ajuster de seuil de taille** en mélangeant directement ces régimes, ni traiter le passage en lots comme un ordre annulé/rechargé. Il reste à qualifier une couverture suffisante au sein d’un seul régime pour comparer le carnet aux prix sur les mêmes origines.

Le [flux Tardis documenté](https://docs.tardis.dev/api/http-api-reference) ne garantit pas une réception sans délai hors de ces fenêtres. Aucun prix, taille par état, score, compte, action de trading ou accès à la réserve. Rejeu du bloc de juin uniquement : `python check.py`.
