# H+1 · Les enchères NY Fed séparent la rareté en quantité et le coût

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Les trois dates sont disponibles via l'[API NY Fed](https://markets.newyorkfed.org/static/docs/markets-api.html). Une enchère ordinaire par date, couverture par titre et champs source. Le [FAQ de juillet 2020](https://www.newyorkfed.org/markets/sec_faq_07152020) et [l'explication du Desk](https://libertystreeteconomics.newyorkfed.org/2016/08/a-closer-look-at-the-federal-reserves-securities-lending-program/) distinguent l'ouverture, la clôture et la publication des résultats.

| Jour | Titres | Nominal accepté / soumis | Taux moyen pondéré (points de base) | Taux maximum (points de base) |
|---|---:|---:|---:|---:|
| 16 juillet 2020 | 125 | 99,69 % | 5,15 | 29,50 |
| 1er juin 2021 | 135 | 99,86 % | 5,12 | 7,20 |
| 1er octobre 2021 | 144 | 91,53 % | 5,97 | 10,90 |

Le jour au taux maximal le plus haut n’est pas celui où la part acceptée est la plus faible. Dans chacun des trois exemples, un seul titre porte tout le rejet de quantité. Donc un taux agrégé et un déséquilibre d'accès à un titre décrivent deux choses différentes. Pas de généralisation sur trois dates.

Ouverture 12:00 et clôture 12:15 ET sur les trois dates ; le champ `lastUpdated` est à 12:15 ou 12:16. Il n’atteste pas l’heure historique de réception par un tiers, et `releaseTime=12:00` ne publie pas les résultats. Un pilote peut préparer une garde au prochain 14:00 ET, avec un témoin 15:00 ET, sous réserve de confirmer le fuseau et la disponibilité. Empreintes des trois réponses : `0e7a31316d35ab18a3e0306b9f2f1f22b1a695ff6550c7843844c298261a4f75`, `4ab239f1054ee5f442d31d81997801b6d744458ee99c2f61590449888253c3bd`, `d37bc47108e8995044c2ad23a93493218cefbf491c72d3e2a2c07e1bd1a43c8d`. Pas de prix par titre, pas de labels BTC, réserve fermée, aucun ordre.
