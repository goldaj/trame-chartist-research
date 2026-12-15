# GRAM — Une relation multi-échelle peut conserver le signal en trois états

Dans cette fixture, chaque signe isolé est indépendant du résultat ; c’est le **produit** de deux signes du même instant qui définit la continuation. Lorsque le signe lent du même instant n’est pas encore reçu, il n’y a pas de relation exploitable avec l’ancien signe indépendant. La fixture compte 24 cas appariés.

| Code | États observés | Plafond de token suivant avec les réponses |
|---|---:|---:|
| Signe rapide + âge | 6 | 12/24 |
| Signe lent public + âge | 5 | 12/24 |
| Deux signes publics + âge | 10 | 16/24 |
| Relation positive / négative / inconnue | 3 | 16/24 |

Une relation codée distingue les huit contextes synchronisés et conserve ici le même plafond que la concaténation. La réutilisation naïve de l’ancien signe lent donne également 16/24 grâce au hasard équilibré hors synchronisation, mais annonce une relation dans 16 cas ; **4/8** relations déclarées sur un signe reporté sont fausses. Cette égalité de score masque donc une différence de certitude. La mutation du futur lent laisse tous les codes antérieurs inchangés (16/16).

Pour un pilote réel, comparer le token relationnel, les marges séparées, les entrées complètes avec âge et un témoin âge/disponibilité, à mêmes origines. Une neutralité constatée et une relation inconnue ne sont pas la même chose. Aucun score de marché ; le lien est imposé dans la simulation. [Protocole avant mesure](PROTOCOL.md) · [Agrégats](metrics.json) · `node check.js`.
