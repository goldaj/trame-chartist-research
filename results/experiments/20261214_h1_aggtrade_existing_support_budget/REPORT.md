# Archives d’exécutions : 45 jours vérifiés, pas un corpus d’apprentissage

45 ZIP BTCUSDT aggTrades 2019 correspondent aux empreintes de reçus locaux et couvrent 12 mois, mais au maximum 1 080 origines horaires (2,47 % des 43 800 origines). Cinq reçus n’ont pas de fichier ; un ZIP supplémentaire est sans reçu et reste exclu. Les compteurs de jours ne prouvent ni l’absence de trous intra-heure ni la disponibilité historique à l’heure d’exécution.

Sur CUT = 55,7143 %, même 1 080 corrections parfaites, toutes de la classe la plus favorable (21 289 observations), plafonneraient à **58,251 %**. Même en réintégrant le ZIP non contrôlé : 58,307 %. Aucun de ces jours ne rejoint TRAIN ≤2016. Verdict : contrôle de mécanisme possible, pas de test d’apprentissage confirmatoire. Il faut une acquisition couvrant d’autres années ou une autre source ; les transactions agrégées cotées USDT ne sont pas un substitut à des exécutions natives USD horodatées à la réception.

[Protocole](PROTOCOL.md) · [Code](h1_aggtrade_existing_support_budget.py) · [Mesures](metrics.json). Pas de nouveau score. Réserve fermée.