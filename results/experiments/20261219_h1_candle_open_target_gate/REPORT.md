# Couleur de la bougie et sens H+1 ne s’accordent pas toujours
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Même BTC/USD Bitstamp, même heure. L'étiquette CUT interclôture concorde **exactement pour les 7 269 paires** de ce contrôle.

| Lot | Ouverture différente de clôture précédente | Corps vs interclôture : labels différents | Dans le plus petit quart des amplitudes USD |
|---|---:|---:|---:|
| Janv.–juin 2018 | 3 338/4 343 | **120/4 343 (2,76 %)** | 116/1 086 |
| Août–sept. et nov.–déc. 2019 | 2 457/2 926 | **167/2 926 (5,71 %)** | 159/732 |

Sur les 287 désaccords binaires, 285 ont des sens strictement inverses et deux incluent une égalité. Ne pas utiliser la couleur de la nouvelle bougie comme étiquette H+1 même avec le même actif, la même place et la même durée. La même forme de token et le même objectif de prévision sont deux choix distincts ; les petits mouvements sont sensibles au prix de départ. Ceci ne mesure pas un avantage, des coûts d’exécution ou une erreur dans les références gelées. Aucun score modèle ou réserve. Double rejeu identique : `20c541b29306ae13aea7711c221e303199943541660bd0a60024742f5858c149`. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018 BTC_2019 CUT.npz`.