# VALID H+1 — La mise à jour bat le gel, même sans oublier de réponses

Même token et prior global roulant pour tous les bras ; les différences ne touchent que les comptes par contexte.

| Token exact | 2018–19 | 2020–21 |
|---|---:|---:|
| Contexte figé | 39,24 % | 33,50 % |
| Mémoire croissante | 40,14 % | 34,60 % |
| Mémoire croissante, poids apparié globalement | 40,42 % | 34,95 % |
| Mémoire roulante 90 jours | 41,35 % | 35,14 % |

Mettre à jour sans oublier améliore le token exact de **+0,90 et +1,10 point** face au gel (IC mensuels [+0,31 ; +1,56] et [+0,43 ; +1,80]), et réduit les deux pertes logarithmiques. Remplacer la mémoire longue par la roulante donne un gain ponctuel supplémentaire, mais face à sa version à poids réduit les intervalles top1 **et** log-loss recouvrent zéro sur les deux lots. La preuve exploratoire porte donc plus nettement sur la **mise à jour** que sur la nécessité d'oublier. La pondération égalise le poids global d'observations admissibles, pas celui de chaque cellule.

Direction CUT inchangée, contrôle de disponibilité réussi, réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
