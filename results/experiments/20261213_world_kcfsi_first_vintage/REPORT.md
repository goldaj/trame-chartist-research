# WORLD : le stress financier n’est ni un taux réel ni son propre millésime

[Protocole](PROTOCOL.md) · [Code](check.py), `python check.py`, assertions sur la première édition précédente, différences et arrondis passées. Les [archives officielles](https://www.kansascityfed.org/research/kcfsi-archive/) donnent des dates d’édition, pas d’heure vérifiée pour cet échantillon.

| Mois observé et édition | Retard du mois clos | Variation entre deux premières éditions | Variation dans l’édition courante | Part du VIX dans cette variation |
|---|---:|---:|---:|---:|
| [Fév. → 10 mars](https://www.kansascityfed.org/documents/6534/kcfsi_0220.pdf) | 10 j | +0,18 | +0,19 | 63 % |
| [Mars → 9 avril](https://www.kansascityfed.org/documents/6537/kcfsi_0320.pdf) | 9 j | +2,48 | +2,49 | 31 % |
| [Avr. → 11 mai](https://www.kansascityfed.org/documents/6539/kcfsi_0420.pdf) | 11 j | −0,43 | −0,48 | 69 % |
| [Mai → 9 juin](https://www.kansascityfed.org/documents/4853/KCFSI_0520.pdf) | 9 j | −0,76 | −0,78 | 27 % |

Le mois précédent est révisé dans les quatre éditions ; amplitude jusqu’à 0,05, mais pas de changement de signe dans ce lot. La correction d’avril touche le titre, pas une correction chiffrée établie. La part VIX est un ratio de contributions à la variation, pas une part de variance. Le détail des écarts de taux et des prix apporte une décomposition distincte : en mars, +0,90 des spreads contre +1,59 d’autres mesures dont +0,77 du VIX. [La méthodologie de Kansas City](https://www.kansascityfed.org/research/economic-bulletin/revamping-kcfsi-treasury-repo-rate-2018/) documente un remplacement de la mesure de financement interbancaire : vérifier la période et la méthode de chaque édition avant de constituer un historique.

Pour un test futur, distinguer niveau publié, variation calculée à partir des premières parutions, et révision annoncée. Comparer à VIX seul et âge seul, pas à un indice révisé actuel ; borne de consommation à minuit le lendemain local, ici 05 h UTC, pas une heure officielle garantie. Ces quatre mois sont un pilote de disponibilité, pas un échantillon pour optimiser un modèle. Aucun prix ni score BTC.
