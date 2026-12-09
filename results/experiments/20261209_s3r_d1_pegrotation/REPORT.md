# D1-659 · PEGROTATION — croiser ETH/BTC et écarts USDC/USDT

**53,811 % contre 55,552 % pour TWIN sur les mêmes 605 jours.** Écart −1,741 point, intervalle par mois [−5,382 ; +1,927]. Avec repli TWIN : 53,962 % contre 54,521 %, 68 corrections, 76 dégradations ; Brier 0,247913 contre 0,247736.

Sur support identique, la permutation donne 53,834 %, la coïncidence simultanée 52,560 % et les marges seules 53,770 %. La permutation change significativement la représentation au sens mécanique (604 fenêtres sur 605), sans gain de direction du bon alignement. Le contrôle simultané inverse aussi le signe d'une famille de colonnes : dans un modèle Ridge symétrique, ce retournement seul est un simple changement de paramétrisation, le contraste utile est bien temporel. Les déviations de parité du ratio USDC/USDT et les variations d'ETH en BTC ne sont pas des taux en dollars ni des preuves de causalité économique. Les fenêtres incomplètes ne sont pas imputées.

[Protocole](PROTOCOL.md), [agrégats et empreintes des archives](metrics.json), [outil](../../../research/token_grammar/pegrotation_d1_659.py). Deux replays exacts ; aucune réserve ouverte. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/pegrotation_d1_659.py daily659/a`.
