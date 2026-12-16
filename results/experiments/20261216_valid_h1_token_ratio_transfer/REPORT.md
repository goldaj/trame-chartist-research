# VALID · Le ratio cross-venue estime mieux les probabilités, pas forcément le quartile gagnant

| Cible / source d’échelle | Novembre 2020 : modal, direct → ratio | Novembre 2021 : modal, direct → ratio |
|---|---:|---:|
| Bitstamp / Bitstamp | 34,12 → 33,23 % | 30,69 → 29,39 % |
| Bitstamp / Binance | 35,75 → 34,12 % | 30,84 → 30,12 % |
| Binance / Bitstamp | 34,12 → 33,97 % | 32,28 → 33,00 % |
| Binance / Binance | 35,89 → 34,71 % | 32,42 → 32,71 % |

La distribution relative améliore la **log-perte sur 8 comparaisons sur 8**, de **0,0180 à 0,0353** selon le lot et le couple cible/source. Les intervalles bootstrap appariés par jour excluent zéro sur **6/8**, descriptivement, sans correction de multiplicité. Pourtant le choix du quartile exact recule dans **6/8**. Chaque bras ratio émet les quatre classes, sans modification de l’alphabet cible. La réduction de log-perte évalue la qualité probabiliste, pas à elle seule une preuve de bonne calibration par classe.

Compte tenu des mêmes chocs de marché, ces huit résultats ne sont pas huit réplications indépendantes. Les deux dates d’évaluation ont 677 et 694 heures ; TRAIN en compte 1 994. Horloges UTC et sommes de contrôle des cinq fichiers Binance vérifiées, aucune prédiction de direction et aucune réserve ouverte. Pour brancher cette estimation dans une grammaire, traiter la tête probabiliste comme un produit distinct du token modal.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](results.json) · [Chargeur](../20261216_valid_h1_token_scale_cross_venue/frozen_loader.py), commande `PYTHONPATH=. python check.py frozen_loader.py <archives-Binance>` depuis le dossier des entrées Bitstamp qualifiées.
