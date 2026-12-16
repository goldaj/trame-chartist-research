# GRAM · Réoptimiser sur les grands sauts récupère des dates avec deux lectures

| 15 625 chemins, deux lectures chacun | Issues certaines | Dates certaines (sur 6 711 vraies) |
|---|---:|---:|
| Meilleure paire fixe (2 et 3) | 5 292 | 1 537 (22,90 %) |
| Arbre adaptatif, objectif toutes issues | **8 574** | 3 184 (47,44 %) |
| Arbre adaptatif, objectif dates | 8 322 | **3 282 (48,91 %)** |

Réutiliser l’ancien arbre construit sans grands sauts ne certifiait aucune date avec le catalogue élargi. En reconstruisant l’arbre **sur ce catalogue plus riche**, à budget de deux lectures strictement égal, il certifie plus du double de dates que la paire fixe. Par rapport à l’arbre qui maximise toutes les issues, prioriser les vraies dates gagne 98 dates mais coûte 252 issues globales, donc 350 absences certaines. Aucun certificat ne contredit un chemin compatible dans ce catalogue.

Ce résultat montre que le choix de mesure peut s’adapter à l’hypothèse sur les sauts plutôt que rogner toutes les certitudes. Il ne prouve pas qu’un chemin de marché appartient au catalogue, ni qu’une coupure mieux reconstruite améliore sa direction future. [Protocole](PROTOCOL.md) · [Code](check.js) · [Comptes](results.json), commande `node check.js`.
