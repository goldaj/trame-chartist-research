# H+1 BTC : l'hystérésis des scores ne bat pas CUT

Test exploratoire sur 26 280 heures TRAIN (2017–2019) et 17 520 heures MONITOR (2020–2021). Les quatre règles préfixées prennent une décision à chaque origine. La référence CUT est figée et le modèle par marge est un témoin de même famille que les deux modèles enrichis.

| Règle | Balanced accuracy | 2020 | 2021 | Erreurs corrigées / ajoutées face à CUT |
|---|---:|---:|---:|---:|
| CUT | 55,308 % | 56,830 % | 53,807 % | 0 / 0 |
| Marge seule | 55,308 % | 56,980 % | 53,658 % | 65 / 68 |
| Contexte courant du score | 55,074 % | 56,718 % | 53,454 % | 240 / 288 |
| Même contexte, retardé de 7 jours | 55,033 % | 56,543 % | 53,545 % | 206 / 258 |

L'historique immédiat du score fait légèrement mieux que le témoin périmé, mais moins bien que la marge seule et CUT, et perd face à CUT dans les deux années. L'écart agrégé est de −0,234 point, intervalle bootstrap apparié par jour à 95 % [−0,485 ; +0,022] point. Ni signal incrémental crédible, ni candidat promu. C'est un résultat sur ces quatre descripteurs du score et non sur toutes les façons d'exploiter l'évolution de la confiance.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py chemin/vers/exotic115/private_predictions.npz` avec Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0. Entrée figée par SHA dans le code ; le protocole et le script ont été hachés avant calcul. [Sortie JSON](metrics.json), [protocole](PROTOCOL.md). Aucun accès à la réserve 2022–2026 ; aucun ordre ou rendement calculé.
