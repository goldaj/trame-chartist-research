# Nasdaq Composite : le modèle à plus de 60 % en 2020 ne s’améliore pas partout

Avec **1 200 séances exactement** de TRAIN dans chaque ère, le modèle simple entraîné en 2005–09 atteint **60,75 %** contre **49,87 %** pour celui entraîné en 2014–18 sur les mêmes 253 séances 2020. La décomposition montre un compromis : il reconnaît beaucoup mieux la classe minoritaire (**72/96 contre 34/96**), et beaucoup moins bien la majoritaire (**73/157 contre 101/157**).

| Lot identique | Écart de rappel ancien − récent, classe minoritaire | Écart de rappel, classe majoritaire | Écart BA |
|---|---:|---:|---:|
| 2019 | −30,19 pts | +28,08 pts | −1,05 pt |
| 2020 | +39,58 pts | −17,83 pts | +10,87 pts |
| 2021 | −7,21 pts | +11,35 pts | +2,07 pts |
| 2019–21, 757 séances | −0,64 pt | +6,53 pts | +2,95 pts |

Le sens du compromis s'inverse deux fois. Ce n’est ni un bénéfice uniforme de l’historique ancien, ni une validation de la pondération par amplitude. Avant de modifier le classifieur, comparer les distributions de marges par époque et la capacité d'un seuil choisi **avant** l’année test à retrouver ce compromis, sans sélectionner la meilleure année a posteriori.

Reconstruction entière unique par tailles de classes après contrôle des corrections, dégradations et de la BA combinée. Les rapports agrégés seuls ne nomment pas les classes hausse/baisse. Pas d'intervalle de confiance additionnel, d'accès à la réserve ni de score BTC. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `node check.mjs ../20261215_world_nasdaq_amplitude_train_era/metrics.json`.
