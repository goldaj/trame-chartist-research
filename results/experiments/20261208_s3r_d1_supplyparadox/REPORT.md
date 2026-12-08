# D1-621 SUPPLYPARADOX — le PMI et les retards de livraison n'ont pas toujours le même sens

**Trois premières éditions horodatées, deux cas avec commandes en contraction et livraisons plus lentes.** La source est le communiqué de l'ISM distribué sur PR Newswire et horodaté 10 h ET. C'est l'heure du fil public, pas la réception à la microseconde. Mars et décembre sont en EST, mai en EDT. Le lendemain à 00 h UTC est la première origine D1 strictement postérieure à ces annonces.

| Mois | Annonce UTC | Première origine D1 UTC | PMI | Commandes | Délais fournisseurs |
|---|---|---|---:|---:|---:|
| [Février 2020](https://www.prnewswire.com/news-releases/pmi-at-50-1-gdp-growing-at-2-1-february-2020-manufacturing-ism-report-on-business-301013570.html) | 2 mars 15 h | 3 mars 00 h | 50,1 | 49,8 | 57,3 |
| [Avril 2020](https://www.prnewswire.com/news-releases/pmi-at-41-5-april-2020-manufacturing-ism-report-on-business-301050619.html) | 1er mai 14 h | 2 mai 00 h | 41,5 | 27,1 | 76,0 |
| [Novembre 2020](https://www.prnewswire.com/news-releases/manufacturing-pmi-at-57-5-november-2020-manufacturing-ism-report-on-business-301181920.html) | 1er déc. 15 h | 2 déc. 00 h | 57,5 | 65,1 | 61,7 |

Au-dessus de 50, la composante fournisseurs rapporte un ralentissement des livraisons, et entre positivement dans un composite à cinq composantes également pondérées. L'écart livraisons − commandes vaut +7,5 points en février, +48,9 en avril et −3,4 en novembre. Remplacer algébriquement la composante fournisseurs par 50 ramènerait le PMI de février de 50,1 à **48,64**, celui d'avril de 41,5 à **36,30**. Approximation à partir des chiffres arrondis, pas un PMI officiel ni une estimation causale. En proie à un choc d'offre ou de demande, le même signe de la composante livraison peut signifier des choses différentes ; tester les composantes et leurs interactions plutôt que déduire d'office le mécanisme.

Pour un éventuel essai : couvrir davantage d'annonces et de régimes, vérifier droits de réutilisation et méthode par millésime, garder les fenêtres d'annonce distinctes des états persistants, comparer commande seule, livraison seule, PMI, et interaction train-seul. Pas de modèle BTC, de téléchargement massif ni de réserve. [Protocole préalable](PROTOCOL.md) · [Données d'audit](metrics.json).