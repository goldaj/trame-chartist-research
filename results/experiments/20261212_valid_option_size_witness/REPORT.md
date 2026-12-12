# Compter les exécutions et les pondérer changent le découpage

[Protocole](PROTOCOL.md) · [Code](check.py) · [Candidat gelé et sources](../20261212_gram_option_expiry_duet/REPORT.md). Mêmes 72 heures avec deux voix, mêmes signes initiateurs, aucun label ni réajustement.

| Pondération | Signes différents sur 144 | Phrases émises | Fermetures / tokens identiques au comptage |
|---|---:|---:|---:|
| Un par exécution | 0 | 19 | 19 / 19 |
| Racine de la quantité | 23 (15,97 %) | 15 | 8 / 5 |
| Quantité | 51 (35,42 %) | 18 | 5 / 2 |

Les quantités ne changent pas beaucoup le nombre total de phrases (18 au lieu de 19), mais **seulement deux phrases** restent identiques. Une quantité est celle du champ `amount`, sans interprétation en notionnel, delta ou exposition. Cela falsifie l'alias « une transaction = une quantité » pour cette grammaire sur ces dates. Il faut préfixer les deux familles en cas de score sur davantage de dates, ne pas choisir la pondération après examen des résultats. Aucune réserve ni statistique individuelle publiée.

Rejeu : `python results/experiments/20261212_valid_option_size_witness/check.py results/experiments/20261212_gram_option_expiry_duet/check.py RÉPERTOIRE_DES_TROIS_GZIP`.