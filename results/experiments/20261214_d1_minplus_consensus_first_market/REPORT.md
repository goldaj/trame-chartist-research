# J+1 · Le consensus refuse trois décisions de découpage, aucune erreur TWIN

Sur les **365 jours 2021**, le consensus ferme 188 fenêtres contre 191 pour le témoin « cumul signé atteint ±3, puis attendre un pas ». Lorsqu'il ferme, **date et signe coïncident toujours**. Les trois fenêtres refusées n'ont aucune erreur TWIN ; un correcteur limité à ces différences n'aurait aucune réparation possible. Cela ne borne pas un modèle agissant sur toutes les fermetures.

| Variante | Équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 55,698 % | 0,249911 | — |
| Consensus | 51,860 % | 0,250683 | 19 / 33 |
| Premier signe | 51,724 % | 0,253908 | 79 / 93 |
| Cumul ±3 puis délai | 51,579 % | 0,250629 | 19 / 34 |

Consensus **−3,838 points** contre TWIN. Intervalle exploratoire mensuel apparié **[−6,957 ; −1,082] points** sur ce lot, sans portée confirmatoire hors épisode. La prudence du parseur sur l'état initial ne sélectionne donc pas des erreurs de direction. Pas de promotion. H+1 présente la même inclusion observée des tokens dans le témoin, pas une preuve d'identité universelle.

Ajustement sur **363 cibles 2020**, précontrôle UTC à trois dates et conservation exacte de TWIN hors fermeture. Aucun prix/résultat par date publié, réserve 2022–26 fermée. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
