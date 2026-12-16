# GRAM · Les sauts qui enjambent l’ancre révèlent ce que la marche unitaire masquait

78 125 chemins fictifs à sept pas. **24 492** changent de signe au moins une fois sans qu’un point observé vaille zéro. La cible est le signe du premier point observé dépassant une profondeur donnée, pas la direction du prochain point.

| Représentation | Deux signes compatibles au seuil 3 | De ces cas, avec un saut sans zéro |
|---|---:|---:|
| OHLC et histogramme | 2 080 | 752 |
| Excursions fermées seulement sur zéro, avec extrêmes par côté | 12 | 12 |
| Excursions fermées sur bascule ou zéro, sans profondeur | 96 | 44 |
| Excursions fermées sur bascule ou zéro, avec profondeur | 0 | 0 |

Contrairement au [test à pas unitaires](../20261216_gram_excursion_depth_order/REPORT.md), ici l’ordre des excursions ne suffit pas sans leur profondeur. À l’inverse, conserver les deux extrêmes d’un bloc qui n’a pas été séparé ne suffit pas dans 12 cas. Avec les deux éléments, les **72 848 chemins touchant le seuil 3** sont correctement restitués, ainsi que l’absence de franchissement pour les autres. Au seuil 5 le témoin global est déjà exact sur cette fixture, donc ce deuxième seuil ne discrimine rien. Les 78 125 mutations du suffixe laissent intacts les fragments déjà fermés.

Une bascule n’invente aucun prix ni instant intermédiaire : la frontière n’est enregistrée qu’à l’arrivée du nouveau point. Cas d’usage suivant : en données réelles, vérifier si les sauts discriminants existent assez souvent avant de tester le pouvoir de prévision. Ces proportions ne sont pas celles d’un marché. Aucun score de marché ni accès à la réserve.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Résultats](results.json).
