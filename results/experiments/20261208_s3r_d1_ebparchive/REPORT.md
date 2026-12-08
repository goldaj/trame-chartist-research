# D1-451 EBPARCHIVE

Après [CREDITCLOCK](../20261208_s3r_d1_creditclock/REPORT.md), deux éditions d'époque retrouvées via l'ancien chemin officiel du Board. Les réponses Wayback pour le chemin officiel actuel ont toutes proposé le 18 août 2022 pour les quatre dates sondées, hors périmètre. Sur l'ancien chemin, les deux dates de juillet pointent vers le 22 juillet 2018 ; le point de fin 2019 propose le 16 mai 2020 et la requête du 30 avril 2020 n'a pas répondu dans son délai. Aucun millésime ALFRED correspondant repéré par titre.

| Capture vérifiée | Dernier mois de l'édition | Nombre de lignes datées | SHA-256 |
|---|---|---:|---|
| [22 juillet 2018 11:58:27 UTC](https://web.archive.org/web/20180722115827id_/https://www.federalreserve.gov/econresdata/notes/feds-notes/2016/files/ebp_csv.csv) | juin 2018 | 546 | `1603f310587bad1567c91f44c8153a95ccc4aacc15ff45648853d8c6218ef092` |
| [16 mai 2020 05:07:50 UTC](https://web.archive.org/web/20200516050750id_/https://www.federalreserve.gov/econresdata/notes/feds-notes/2016/files/ebp_csv.csv) | avril 2020 | 568 | `43a6e690f763ea5345f1dc454b565d89e61f48d49961837452b9f19a1a5e06df` |

Les deux captures retournent des CSV différents avec les colonnes attendues. La capture de juillet inclut des cellules EBP non vides pour les **six mois** signalés manquants dans l'édition du 6 juillet par [le Board](https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html). Cela est compatible avec la correction du 12, sans prouver que le 22 est une copie exacte ou la première édition corrigée. Les 546 lignes communes diffèrent sur la cellule EBP imprimée entre ces captures ; aucune taille de révision ni valeur republiée. Réserver ces jalons à la date des captures ou plus tard. Deux éditions isolées ne suffisent pas à une jointure mensuelle 2017–21 ; avant modèle, inventaire de couverture à partir de l'ancien chemin et gate conservatrice.

[Protocole](PROTOCOL.md) · [Code de contrôle](audit.py). Aucun ajustement, réserve 2022–26 fermée, aucun ordre.
