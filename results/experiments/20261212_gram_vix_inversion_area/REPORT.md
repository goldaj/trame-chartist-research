# Une inversion VIX peut rester ouverte après le retour du signe

[Protocole](PROTOCOL.md) · [Code](check.py) · [Horloge et source](../20261212_world_vix_term_causal_grid/REPORT.md). Les indices Cboe à 9 jours et 3 mois forment un écart relatif. On commence quand le court dépasse le long et on attend que le cumul de l'écart depuis ce début soit effacé, sans compter les jours où le marché ne publie pas. Les fenêtres actives sont toutes pré-2022.

| Règle de fermeture | Frontières | Durée médiane (séances) | Frontières communes avec le cumul |
|---|---:|---:|---:|
| Premier retour de signe | 79 | 3 | 15 |
| Solde en unités de signe | 47 | 5 | 15 |
| Solde en amplitude relative | 44 | 4,5 | 44 |

Pour les débuts communs, le solde d'amplitude ferme en médiane une séance plus tard que le retour de signe. La faible coïncidence avec le solde unitaire prouve que le moment de coupure dépend de l'amplitude, pas seulement de l'alphabet hausse/baisse. Avec seulement 44 frontières, filtrer la décision sur la frontière seule ne doit pas être confondu avec tester le bloc VIX couvrant 2 077 séances. Fixture : signes identiques, fermeture différente selon l'ampleur du retour ; validation de préfixe exhaustive sur toutes les longueurs observées. Aucune prévision ou série de valeurs republiée.

Rejeu : `python results/experiments/20261212_gram_vix_inversion_area/check.py PRÉFIXE_CBOE`.