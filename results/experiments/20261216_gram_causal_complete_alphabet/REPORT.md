# GRAM — Fermer dès que les trois familles ont été vues maximise la couverture, pas la prévision

| Agrégat synthétique | 3 occurrences de chaque famille | 4 occurrences de chaque famille |
|---|---:|---:|
| Mots | 1 680 | 34 650 |
| Blocs complets, fermeture dès couverture | 3 192 | 84 246 |
| Blocs complets, longueur fixe 3 | 1 620 | 40 320 |
| Blocs complets, longueur fixe 4 | 2 160 | 60 480 |
| Mots avec un fragment encore ouvert à la fin | 1 248 | 26 610 |

Sur **36 330** mots, la fermeture causale donne toujours autant de blocs complets que le meilleur découpage rétrospectif, même si on permet à ce dernier de sauter des pas. Pourquoi : le premier bloc complet du futur ne peut pas finir avant le premier préfixe complet. Le remplacer par ce préfixe laisse au moins autant de suffixe et tous les autres blocs ultérieurs intacts ; répéter l’argument. Ce résultat suppose que le seul objectif est le **nombre** de blocs contigus complets, pas leur durée, leur ordre interne ni une cible directionnelle. Les **467 250** vérifications de préfixe n’ont pas modifié un bloc déjà émis. Même histogramme et mêmes bords : `AAAABBBBCCCC` ferme d’abord au pas 9, `AAAABBBCBCCC` au pas 8. À quatre occurrences, les durées observées vont de 3 à 9 pas.

**Décision :** employer cette grammaire comme témoin de couverture pour le token monde, en gardant explicitement les familles absentes et l’âge du suffixe. Comparer à un découpage fixe sur les mêmes origines et à budget de durée comparable ; le simple fait d’émettre plus de blocs complets n’est pas un avantage informationnel prouvé (il est imposé par la règle). Aucun modèle ni marché, aucun accès réservé. [Protocole](PROTOCOL.md) · [Code](check.mjs) (`node check.mjs`) · [Agrégats](metrics.json).
