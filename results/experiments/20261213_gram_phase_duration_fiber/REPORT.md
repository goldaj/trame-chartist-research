# GRAM : préserver les durées ne préserve pas leur position dans la séance

[Protocole avant test](PROTOCOL.md) · [Code](check.mjs), `node check.mjs`.

| Témoin | Mots avec au moins une alternative / 729 | Alternatives distinctes sommées par mot |
|---|---:|---:|
| Même squelette et mêmes durées par signe | 720 | 7 920 |
| + même occupation avant la moitié | 691 | 3 676 |

Le contrôle strict conserve 46,4 % des alternatives du contrôle simple. Exemple : `3,1,1,1,1,1` et `1,1,1,1,3,1` ont les mêmes durées par signe, mais les fragments positifs occupent respectivement trois et deux unités avant la moitié. Sur 29 mots, le contrôle plus strict ne fournit plus de permutation informative alors que le contrôle simple en fournit.

Ce contrôle complète [REENTRYORDER](../20261207_s3r_exotic_reentryorder/REPORT.md), sans annuler son constat : fixer les durées par signe suffit pour son contraste, pas pour un contraste affirmant isoler l'ordre à exposition temporelle constante. Pour une séance réelle, figer les bornes, conserver le fragment ouvert et son temps déjà passé à part, apparier le support du candidat et du témoin, publier les mots non permutables. Ne pas traiter les alternatives comme des observations indépendantes. Fixture synthétique, aucun fit.