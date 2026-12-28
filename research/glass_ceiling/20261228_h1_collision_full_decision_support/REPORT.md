# Collision H+1 : le prior légal ne change aucune direction sur son enveloppe complète

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 12 archives 2018 seulement, 8740 origines TRAIN, 13552 comparaisons exactes avec des fractions sur tableaux synthétiques ; 32805 tests de mode et 262440 contrôles de préfixe. L'orientation LAST est inversion du dernier signe binaire. Comparaison exacte par produits croisés, aucun seuil flottant.

| Bras | Enveloppe légale | Vues TRAIN | Différences vs LAST dans enveloppe | Parmi vues | Origines TRAIN en cellules divergentes | Bascules nominal→légal |
|---|---:|---:|---:|---:|---:|---:|
| DIRECTED | 36 | 30 | 5 | 2 | 9 | 0 |
| UNDIRECTED | 46 | 26 | 13 | 3 | 14 | 0 |
| VERTEX | 24 | 18 | 5 | 2 | 16 | 0 |
| FIX4 | 12 | 12 | 0 | 0 | 0 | 0 |
| CLOCK-LAG | 84 | 48 | 27 | 9 | 31 | 0 |
| TOKEN-LAG | 36 | 30 | 7 | 4 | 23 | 0 |

**Aucune bascule de prior sur les 238 cellules légales (avec répétition par bras)** ; aucun ex aequo dans ces cellules. Les 6 tables ne changent donc pas de direction sur cette enveloppe si le TRAIN et le seuil restent figés, quels que soient les prochains mots. FIX4 est également un alias exact de LAST sur son alphabet légal complet (12/12 cellules), alors que le nominal contient des états impossibles susceptibles de produire une direction différente. DIRECTED a seulement 9/8 740 origines TRAIN en cellules divergentes, CLOCK-LAG 31/8 740 ; les autres différences se concentrent souvent sur cellules jamais vues. Le fait que tous les bras soient identiques à LAST sur le deuxième DEV n'était pas pour autant une identité universelle : cinq bras ont de vraies différences sur l'enveloppe prudente, et certains états non vus pourraient être atteignables. L'enveloppe projette sur deux derniers signes, donc peut inclure des cellules supplémentaires.

Pas de nouvelle évaluation de marché, pas de réentraînement, aucun dossier DEV lu ni réserve 2022–2026. Ne pas confondre l'identité de décision du prior avec l'égalité de probabilité ou la performance.
