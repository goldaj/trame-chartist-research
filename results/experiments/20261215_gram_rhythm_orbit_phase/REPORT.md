# GRAM — Conserver la phase d’un motif, pas seulement sa forme

Deux suites peuvent être le même rythme pris à deux endroits différents. Le code regroupe huit pas binaires en un motif circulaire (rotation lexicographique minimale) et, en option, garde le nombre de pas qui sépare le motif canonique du début observé. Les 256 fenêtres ont toutes le même contenu disponible entre bras. Le choix de la phase ne regarde pas la suite.

| Code | États distincts | Meilleur score sur reprise cyclique | Meilleur score si la suite est indépendante |
|---|---:|---:|---:|
| Chronologique | 256 | 256/256 | 256/512 |
| Motif sans phase | 36 | 163/256 (63,67 %) | 256/512 |
| Motif avec phase | 256 | 256/256 | 256/512 |

Le motif seul ne permet pas de retrouver la prochaine position dans le cycle même si le rythme continue parfaitement. Avec la phase, on reconstruit toutes les fenêtres et la règle explicite du premier pas de la fenêtre réussit 256/256 dans ce monde cyclique imposé. Le dernier bit seul donne 128/256. Sur une suite indépendante de la fenêtre, la même règle tombe à 50 %. L’invariance à la continuation est vérifiée sur les 512 paires. C’est une fixture construite, pas la découverte d’une périodicité des marchés.

Prochain test utile si cette famille arrive à un pilote : mesurer le partage d’exemples entre phases sans jeter l’ancrage temporel, contre le code chronologique à même durée, et une continuation brisée. Le nombre de motifs passe de 256 à 36 seulement si la phase reste un champ séparé ; la paire n’a pas moins d’états que le code brut. Ne pas confondre partage de paramètres et compression.

[Protocole avant mesure](PROTOCOL.md) · [Données agrégées](metrics.json) · `node check.js`.
