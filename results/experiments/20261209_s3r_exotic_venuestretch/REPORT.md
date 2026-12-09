# H1-738 · VENUESTRETCH — désaccord de taille entre places

**Pas de gain établi.** 56,132 % contre 56,154 % pour CUT sur **les mêmes 36 639 heures**. Écart −0,022 point, intervalle par mois [−0,164 ; +0,121] point. Avec repli CUT et couverture complète : 55,698 % contre 55,714 % sur 43 800 origines ; 331 corrections et 341 dégradations. Le Brier est à 0,245596 contre 0,245642 ; même légère différence avec les marges seules et la rotation.

| Lecture | Précision équilibrée sur support commun |
|---|---:|
| CUT | 56,154 % |
| Rang relatif signé × position moyenne de clôture | 56,132 % |
| Rang relatif absolu | 56,140 % |
| Rang relatif décalé dans la fenêtre | 56,151 % |
| Marges seules | 56,132 % |

Changer l'écart de rang modifie les champs sur 36 527 fenêtres ajustables. Le produit testé ne transforme pas cette différence en gain directionnel. Bitstamp BTC/USD et Binance BTC/USDT conservent leurs unités et leurs historiques distincts ; seuls les rangs et géométries logarithmiques internes à chaque place sont rapprochés. Pas d'interprétation en prime, ni duplication des cibles.

[Protocole](PROTOCOL.md), [agrégats et 53 empreintes Binance](metrics.json), [outil](../../../research/token_grammar/venuestretch_h1_738.py). Deux replays exacts sous CPU, causalité de la fenêtre, invariance d'unité et témoins synthétiques vérifiés ; réserve fermée. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/venuestretch_h1_738.py exotic738/a`.
