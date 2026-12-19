# Bitstamp octobre 2018 : 530 transpositions séparent les deux témoins

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](aggregate.json). Deux exécutions `python3 check.py <dossier-des-archives>` identiques, sans appel externe. Sur 120 heures et 7 200 bougies minute continues en UTC, **117 heures reproduisent exactement l’OHLCV horaire natif**. Les trois autres diffèrent seulement sur l’ouverture ; elles ont été écartées sans ajuster le protocole. Les 117 heures ont des écarts non nuls entre certaines clôtures et ouvertures suivantes : les écarts sont préservés à leur minute lors des transpositions.

| Filtre des clôtures | Filtre OHLC natif | Transpositions distinctes | Rythme changé |
| --- | --- | ---: | ---: |
| Rejet | Rejet | 262 | 30 |
| Rejet | Admis | 219 | 20 |
| Admis | Rejet | 311 | 19 |
| Admis | Admis | 6 000 | 394 |

Sur 6 792 transpositions distinctes, **530** (7,80 %) reçoivent des verdicts opposés. Les 111 autres transpositions prévues échangent des formes identiques et sont exclues de ce dénominateur. Parmi les 6 219 admises par OHLC, 832 touchent au moins une minute de volume nul. Les invariants de volume total, de clôture finale, de maintien des écarts à leur minute et d’inversion passent tous. Une permutation est un chemin contrefactuel, pas une nouvelle observation : les chiffres ne mesurent ni un taux de panne, ni une disponibilité historique, ni une performance de prévision. Il s’agit du lot d’octobre 2018 déjà utilisé pour les masques, pas d’une reproduction de mai 2017. Aucun prix brut, ajustement, score directionnel, accès à la réserve ou candidat promu.
