# GRAM — être appariable après coup ne suffit pas

[Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Support statique](../20261213_gram_matched_clause_support/REPORT.md)

176 clauses synthétiques fermées ; 12 ordres prédéfinis. L'appariement impose ouverture, délai, comptes des deux flux et signe initial.

| Couverture | Médiane (min–max) |
|---|---:|
| Un donneur d'issue opposée existe quelque part | 84 (84–84) |
| Un donneur de même clé existe déjà, issue quelconque | 72 (72–72) |
| Un donneur opposé existe déjà, diagnostiqué après coup | 48,5 (43–53) |
| Le précédent donneur connu change réellement l'issue | 36,5 (33–41) |

L'avant-dernière ligne connaît l'issue courante pour compter le potentiel ; seule la dernière construit un témoin sans l'utiliser pour choisir le donneur. Les clés sont disponibles à fermeture, pas à l'ouverture. Une mutation des issues futures ne change aucune émission à ce point de coupe. Sur des flux réels, ne faire entrer un donneur dans le dictionnaire qu'à sa clôture effective, ne pas recycler la clause courante et publier séparément couverture appariée et changements de valeur. Aucun prix, modèle de prévision, ordre ou réserve. Deux replays exacts.