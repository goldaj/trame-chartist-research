# GRAM · Réapprendre quel filtre suivre améliore légèrement un mélange de régimes fictifs

| Brier ↓ sur l’hybride fictif | Score | Exactitude |
|---|---:|---:|
| Bascule de risque constant seule | 0,23389 | 62,07 % |
| Durée latente seule | 0,24098 | 61,21 % |
| Trois experts à poids égaux | 0,23063 | 62,25 % |
| Mélange réappris après chaque réponse | **0,22817** | **62,53 %** |
| Sélection dure selon les mêmes poids | 0,23238 | 60,29 % |
| Mélange avec réponses retardées de huit pas | 0,23169 | 61,87 % |
| Simulateur qui connaît le régime, pas la réponse | 0,18962 | 70,13 % |

Le mix améliore la Brier d’environ **1,07 %** face aux poids égaux et l’exactitude de **0,28 point**. Il ne suffit pas pour anticiper correctement chaque changement. Sur la famille de durées fixes, le filtre durée seul garde l’avantage (0,19999 contre 0,20879 pour le mix dans ce tronçon) ; sur le bruit, le neutre seul reste meilleur (0,25 contre 0,26193). Sur les quatre générateurs purs, le mélange est raisonnable mais ne domine jamais le meilleur expert du régime. La bascule dure amplifie l’erreur de choix d’expert dans l’hybride.

Les quatre générateurs d’origine ont été rejoués, toutes les comparaisons partagent les mêmes graines, et les 480 mutations de réponses futures conservent les prévisions antérieures et à la coupure. Ce résultat suggère de comparer un mélange réappris à ses poids fixes et à un expert neutre, plutôt que seulement à une bascule dure. Aucun résultat BTC ni accès à la réserve.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Chiffres](results.json).
