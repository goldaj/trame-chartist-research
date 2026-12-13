# GRAM · Les volumes acheteurs ne suffisent pas à reconstituer la ponctuation

[Protocole avant analyse](PROTOCOL.md) · [Code](check.mjs), `node check.mjs`. Deux fixtures de six transactions, mêmes prix chronologiques alternant 100 et 101, signe précédent positif. Les 64 ordres de signes sont regroupés par OHLC, volumes/contre-valeurs total et acheteur et compte.

| Quantités | Signatures distinctes | Signatures à plusieurs chemins | Nombre de bascules ambigu | Seuil de deux ambigu |
|---|---:|---:|---:|---:|
| Toutes égales | 16 | 12 | 10 | 5 |
| Puissances de deux ordonnées | 64 | 0 | 0 | 0 |

À tailles égales, `+-----` et `--+---` ont un seul achat, au même prix de 100. Même bougie et mêmes agrégats, mais **un** contre **trois** changements de signe. La contre-valeur acheteuse, le nombre de trades et la présence de ventes sont connus et ne lèvent pas cette ambiguïté. La fixture en puissances de deux montre qu'avec des tailles individuelles **connues et dans cet ordre**, une signature peut suffire ; ce n’est pas le contenu d’une bougie du marché. Ajouter des signes plus tard laisse la signature passée intacte. Aucune hypothèse de fréquence ni de direction BTC, pas de réserve.