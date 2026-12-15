# GRAM · Sur les signes BTC, moins de tokens ne veut pas dire moins de bits

Transfert du [découpage réversible par ambiguïté d'ordre](../20261215_gram_unique_trail_segments/REPORT.md) sur **17 544 mots réels de 12 signes M5**, BTC/USD Bitstamp. Tous les bras reconstituent exactement tous les signes. En 2021 le découpage par ambiguïté utilise 27 551 tokens au lieu de 34 879 pour le découpage naïf (−21,0 %), mais le coût reste plus élevé que pour la coupe fixe ou le témoin Markov.

| Bits idéaux par signe | 2020 | 2021 |
|---|---:|---:|
| Fréquence simple des signes | 1,043 | 1,032 |
| Markov à un signe de contexte | **1,037** | **1,027** |
| Coupe fixe six, rang entier sans perte | 1,062 | 1,052 |
| Coupe au premier embranchement | 1,299 | 1,291 |
| Coupe avant ambiguïté | 1,182 | 1,173 |
| Ambiguïté jusqu'à deux ordres, rang optionnel | 1,105 | 1,096 |

Le rang réduit les frontières nécessaires mais ne compense pas le prix de la longueur variable. En 2021 le meilleur bras adaptatif coûte **0,249** bit par signe pour les longueurs et **0,099** pour les rangs, et 11 060 tokens sont émis après une lecture supplémentaire. La coupe fixe ne subit pas ce retard et encode le rang quand le graphe est ambigu. Les bits sont des longueurs théoriques sous des lois apprises, pas la taille d'un fichier sérialisé ; les statistiques partagées ne sont pas incluses. Le signal directionnel n'a pas été testé. Ce résultat ne justifie pas un pilote BTC prédictif coûteux sans autre mécanisme.

Lissage 0,5 ajusté sur 26 278 mots 2017–19, aucune lecture des valeurs réservées. Contrôles de mutation hors horaire, refus des trous M5, et décodage exact. Les fenêtres sont des mots horaires observables, pas forcément les mêmes cas étiquetés que CUT. Rejeu `python check.py <archives M1 Bitstamp> <code du pilote synthétique>`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).