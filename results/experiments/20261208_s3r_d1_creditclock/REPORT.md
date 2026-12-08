# D1-450 CREDITCLOCK

Qualification documentaire pour une grammaire qui croiserait le stress du crédit avec BTC à J+1. Aucun téléchargement de série, label ni entraînement.

| Source | Ce qui est établi | Décision |
|---|---|---|
| [ICE BofA US High Yield OAS via FRED](https://fred.stlouisfed.org/series/BAMLH0A0HYM2) | Mesure quotidienne de clôture ; FRED indique un historique roulant de trois ans depuis avril 2026 et signale les droits d'ICE. | Couverture 2017–21 non disponible par la route courante. Ne pas traiter une date de clôture comme heure de réception. |
| [CMDI, avis officiel de la New York Fed](https://www.newyorkfed.org/newsevents/mediaadvisory/2022/0617-2022) | Travail présenté en janvier 2021, [illustration publiée en février 2021](https://libertystreeteconomics.newyorkfed.org/2021/02/measuring-the-forest-through-the-trees-the-corporate-bond-market-distress-index/). Première publication régulière le 29 juin 2022 à 10 h EDT (14 h UTC). | Ne pas joindre l'historique reconstruit aux observations antérieures. Le billet de 2021 est un instantané publié à sa propre date, pas une série disponible aux dates représentées. |
| [EBP, note du Board](https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html) | Service mensuel lancé en 2016, publication visée après 10 h le quatrième jour ouvré, mais reports possibles ; les révisions peuvent porter sur tout l'historique. Publication erronée le 6 juillet 2018 avec six mois manquants d'octobre 2017 à mars 2018, correction le 12 juillet. | Candidat si l'on retrouve deux éditions authentiques et datées pour vérifier le pipeline. Une garde fixe appliquée au CSV actuel n'annule pas les révisions. |

[FRED BAA10Y](https://fred.stlouisfed.org/series/BAA10Y) montre une autre série journalière, mais ses notes réservent les droits sur les données Moody's. Ne pas en exporter ni archiver les observations pour ce cycle. La voie la plus pertinente côté EBP est de chercher des instantanés publiés à l'époque, les horodater par édition et refuser le lancement tant qu'on ne peut pas démontrer couverture et disponibilité, même pour les contrôles. Même avant une jointure à J+1, comparer une date d'observation à la date d'édition est indispensable.

[Protocole](PROTOCOL.md). Audit documentaire uniquement : aucune prétention de signal prédictif, réserve 2022–26 fermée, aucun ordre.
