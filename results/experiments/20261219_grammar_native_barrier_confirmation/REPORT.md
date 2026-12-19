# Un seuil touché n'est pas un seuil confirmé

Sur 120 heures M1 Bitstamp BTC/USD, **90 heures** touchent une bande de ±20 pb, **83** ferment au moins une minute au-delà et **70** la confirment par deux clôtures actives consécutives du même côté. L'ancre est fixe (première ouverture minute à volume positif), et les trois variantes lisent le même chemin.

| Règle | Haut | Bas | Aucun | Sens opposé au premier contact | Retard médian / maximal, signe conservé |
|---|---:|---:|---:|---:|---:|
| Premier contact | 40 | 50 | 30 | — | — |
| Première clôture au-delà | 37 | 46 | 37 | 8 | 0 / 10 min (75 h) |
| Deux clôtures consécutives | 30 | 40 | 50 | 6 | 1 / 30 min (64 h) |

Le retard est mesuré **à partir de la clôture de la minute du contact**, seule horloge comparable à ce pas. Ce n'est pas un délai de transaction ni un temps de réception. Aucun contact double observé, mais le test synthétique le garde indéterminé et vérifie que les préfixes ne réécrivent pas les événements acquis. Retour à l'intérieur ou minute sans volume compte comme une interruption de la série. Raccord HLCV sur 120/120 heures ; deux exécutions identiques.

**Décision :** garder les trois règles distinctes : attendre une confirmation filtre 20 signaux et en retourne six par rapport à la première touche. On ne sait pas si ce filtre améliore la prévision suivante. Pas de score, aucune promotion, réserve fermée. [Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](aggregate.json).
