# Rang d'amplitude H+1 : deux alias sur alphabet entier, six seulement sur cellules vues

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Lot parent](../../../results/experiments/20261228_h1_sign_conditioned_magnitude_rank/REPORT.md)

TRAIN identique 8 725 heures, 4 386 non-hausses et 4 339 hausses. Les produits croisés exacts sont comparés à LAST sur toutes les cellules nominales, et pas seulement aux décisions de DEV. La marge signée vaut 2p−1 alignée sur la direction LAST ; positive implique même décision.

| Bras | États nominaux | Occupés TRAIN | Différences nominales | Différences vues | Différences non vues | Marge minimale sur occupés (%) |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 2 | 2 | 0 | 0 | 0 | 12,466 |
| ALL | 6 | 6 | 0 | 0 | 0 | 7,014 |
| SAME | 8 | 6 | 1 | 0 | 1 | 5,261 |
| OPP | 8 | 6 | 1 | 0 | 1 | 6,704 |
| JOINT | 32 | 18 | 8 | 1 | 7 | -19,566 |
| ROT-SAME | 8 | 6 | 1 | 0 | 1 | 3,548 |
| ROT-OPP | 8 | 6 | 1 | 0 | 1 | 7,328 |
| LAG-SAME | 8 | 6 | 1 | 0 | 1 | 6,971 |
| COUNT | 6 | 6 | 0 | 0 | 0 | 2,016 |
| CONTRAST | 8 | 6 | 1 | 0 | 1 | 10,048 |

**ALL et COUNT sont exacts LAST sur tous leurs états (6 + 6), tous occupés.** SAME, OPP, ROT-SAME, ROT-OPP, LAG-SAME et CONTRAST sont exacts LAST sur six cellules vues chacune, mais une des deux cellules nominales inconnues diffère (leur probabilité par défaut dépend du déséquilibre de classe TRAIN). Ces groupes inconnus n'étaient pas vus en DEV ; ne pas certifier une identité sur des marchés futurs si l'inconnu apparaît. JOINT diffère sur huit des 32 cellules (une occupée par seulement cinq origines TRAIN et sept non vues), ce qui explique une très faible possibilité de correction dans le lot parent. Zéro égalité exacte. Pour les deux alias complets figés, davantage de dates ne crée aucune nouvelle direction ; refit ou grammaire différente peut changer ce constat.

4 096 fixtures, 94 cellules nominales dont 68 vues, 14 différences (une vue, 13 non vues). Deux exécutions identiques, SHA16 vérifiés, aucun label DEV utilisé pour le certificat ; pas de nouveau backtest, prix ou décision individuelle publiés. Aucun accès réserve, ni promotion.
