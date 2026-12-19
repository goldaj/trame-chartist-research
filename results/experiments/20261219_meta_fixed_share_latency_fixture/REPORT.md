# Un routeur rapide peut s'effondrer quand les réponses arrivent trop tard
[Protocole](PROTOCOL.md) · [Code](fixture.js). Les experts sont artificiellement opposés et la qualité du meilleur est fixée par construction. Moyennes de cinq graines, 4 096 origines chacune ; double rejeu, causalité de préfixe vérifiée.

| Longueur de régime | Retour après | Partage fixe | Sans partage | Décisions tous les 64 pas | Expert 0 | Connaît le régime |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 1 | 54.99 | 49.75 | 49.73 | 50.38 | 75.62 |
| 16 | 4 | 46.89 | 48.75 | 49.63 | 50.38 | 75.62 |
| 16 | 16 | 41.94 | 49.51 | 50.24 | 50.38 | 75.62 |
| 64 | 1 | 69.18 | 49.89 | 25.67 | 50.03 | 75.62 |
| 64 | 4 | 66.82 | 49.06 | 25.74 | 50.03 | 75.62 |
| 64 | 16 | 57.39 | 46.84 | 25.36 | 50.03 | 75.62 |
| 256 | 1 | 73.7 | 51.61 | 63.01 | 50.7 | 75.62 |
| 256 | 4 | 73.29 | 51.13 | 62.66 | 50.7 | 75.62 |
| 256 | 16 | 70.95 | 48.81 | 63.39 | 50.7 | 75.62 |

Scores en % d'exactitude équilibrée. L'oracle de régime est proche de 75 %, pas 100 %, car il ignore la réponse. La mise à jour rapide a besoin de suffisamment de résultats réglés **avant** que le régime ne change à nouveau. Un retour lent peut rendre l'apprentissage pire qu'une règle fixe : il reflète un régime passé. Les constantes, le niveau de signal et le rythme des ruptures sont imposés, pas mesurés sur BTC. Aucun marché, score de déploiement ou accès à la réserve.