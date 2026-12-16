# VALID — Le gain d’amplitude tient à la concentration récente
Sur les **mêmes 17 519 heures par lot Bitstamp** et 8 760 observations TRAIN que le premier essai, le signal pris sur les 24 dernières variations donne un meilleur Brier ordinal que les témoins pris un jour ou une semaine plus tôt. Les seuils de la concentration récente, définis en 2017, sont gelés pour les trois bras.

| Source en ligne | Brier 2018–19 | Brier 2020–21 |
|---|---:|---:|
| Ratio seul | 0,206565 | 0,205063 |
| Concentration récente | **0,205729** | **0,204099** |
| Décalage de 24 h | 0,206515 | 0,205097 |
| Décalage d'une semaine, même heure UTC | 0,206669 | 0,205136 |

Récente moins témoin hebdomadaire : **−0,000940** (IC descriptif à 95 % par blocs −0,001503 à −0,000395) puis **−0,001037** (−0,001571 à −0,000491). À paramètres figés, l'écart est plus faible et incertain sur le premier lot. Les témoins temporels contrôlent la phase calendaire et le simple ajout d'un champ, pas tout facteur confondant. Ce contrôle réutilise les lots d'origine et ne confirme pas un transfert entre marchés. Les taux de tokens exacts récents sont 27,97 % et 28,60 %. Aucune décision CUT modifiée, aucune réserve lue.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Résultats complets](results.json).
