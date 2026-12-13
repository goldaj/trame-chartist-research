# H+1 · Triage de sources indépendantes de la bougie

Revue de la documentation primaire seulement. Critères avant téléchargement ou ajustement : observations antérieures à 2022, accès autorisé sans frais ni transmission d'identité, nature du champ (événement horodaté, état de carnet, réception), horloge vérifiable. Aucun flux utilisateur ni données de compte.

| Source | Apport candidat | État du contrôle |
|---|---|---|
| [Aisot Bitstamp BTC/USD](https://huggingface.co/datasets/AisotTechnologies/aisot_btc_lob_trades) | Quatre mois en 2018 ; snapshots minute, profondeur jusqu’à 5 000 par côté ; exécutions milliseconde | Accord d’accès nominatif exigé, accès aux fichiers non obtenu ; pas de réception séparée établie, pas de demande d’accès. |
| [Li et al., Coinbase L3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10813935/#sec3-entropy-26-00024) | Activité d’ordres et carnet reconstruits à partir d’un WebSocket ; température/entropie comme idée de représentation | Les auteurs indiquent un accès sur demande. Ils documentent la précision des événements, pas une horloge de réception indépendante dans le passage vérifié. Aucun contact. |
| [Kraken export historique de taux de financement](https://support.kraken.com/articles/export-historical-funding-rates) | Autre variable : financement effectivement réglé, par contrat natif ; historique depuis lancement annoncé | Page publique repérée. Fichiers et première date du contrat inverse non vérifiés ici. Ne pas traiter une échéance annoncée comme publication effective, ni substituer le contrat linéaire au contrat inverse. |

Un timestamp à la microseconde n'est pas une preuve de réception. Ne pas réessayer l’[API BitMEX 403](../20261213_h1_bitmex_quote_rest_window/REPORT.md), ni demander d'identifiant pour Aisot tant que la valeur d'une seconde horloge n'est pas établie. La voie Kraken est distincte du carnet : qualifier contrat et disponibilité historique avant un pilote, vérifier le registre pour exclure un réemploi. Aucun fichier de marché téléchargé ni score, aucune réserve ouverte.
