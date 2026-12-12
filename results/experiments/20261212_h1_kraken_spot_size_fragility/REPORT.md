# Kraken Spot : la taille de l’exécution change le signe de flux

[Protocole](PROTOCOL.md) · [Code](check.py). Même [échantillon Kraken Spot du 1er juillet 2019](../20261212_h1_kraken_tardis_receive_guard/REPORT.md), restauré une fois à empreinte identique après [cache absent](PREFLIGHT.md). **132 fenêtres de 10 min**, événement et réception connus avant la borne. Valeurs ci-dessous uniquement des agrégats, aucun volume par fenêtre.

| Variante contre signe de quantité brute | Différences | Signes opposés | Ties dans la variante |
|---|---:|---:|---:|
| Nombre d'exécutions plutôt que quantité | 27 | 26 | 1 |
| Quantité plafonnée au p90 de l'heure antérieure | 15 | 15 | 0 |
| Omettre la plus grosse exécution, déterministe | 14 | 14 | 0 |

Les deux variantes de robustesse contredisent la quantité brute ensemble sur **9 fenêtres**. Le p90 utilise **738 à 8 007** exécutions d'une heure antérieure selon la fenêtre, réception acquise au début ; les perturbations postérieures n'affectent aucun seuil. Le témoin fictif isolant une grosse exécution reproduit le mécanisme. Compte et quantité sont des observations de pression différentes ; émettre séparément « majorité du nombre », « majorité du volume » et « dépend du plus gros événement », plutôt que croire que trois versions en accord donnent trois sources indépendantes.

Pas de preuve qu'une variante prédise mieux le BTC, ni que cette journée se généralise. Rejeu `python check.py kraken-20190701.csv.gz` avec fichier autorisé ; aucun prix, labels ou sorties par cas publiés ([conditions Tardis](https://docs.tardis.dev/legal/terms-of-service)).