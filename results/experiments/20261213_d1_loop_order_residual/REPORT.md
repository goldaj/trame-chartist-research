# D1 · Le résidu d’ordre des boucles ne bat pas TWIN

Les huit dernières heures du jour UTC clos donnent 661 boucles locales observées sur 1 826 jours. Le contrôle réordonne exhaustivement les six symboles intérieurs en conservant histogramme et extrémités. Le candidat décrit le fait et le moment de fermeture **en excès de ce témoin**. Un fragment ouvert reçoit son état censuré à l’origine, jamais son heure future.

| Bras | Précision équilibrée | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Résumé + attentes, sans résidu d’ordre | 53,377 % | 0,248123 | 108 / 128 |
| Résumé + résidu d’ordre | 52,767 % | 0,248108 | 130 / 160 |
| Même modèle complet, résidus ramenés à moyenne TRAIN à l’inférence | 53,326 % | 0,248105 | 112 / 133 |

Différences du complet, IC appariés par mois : vs TWIN −1,754 point [−3,728 ; +0,254] ; vs résumé −0,610 point [−2,104 ; +0,824] ; vs ablation à modèle fixe −0,559 point [−2,076 ; +0,880]. L’ablation change 187 décisions, dont 101 (54,0 %) lorsque le fragment est ouvert. L’ordre intervient donc effectivement hors fermeture, mais n’améliore pas les décisions sur ce lot. Le léger mieux en Brier face au résumé réajusté ne bat pas le modèle fixe masqué ni TWIN. Aucun gain directionnel établi ; éviter d'optimiser une autre tolérance ou durée sur 2017–21.

[Protocole avant fit](PROTOCOL.md) · [Code](replay.py). Origines et prévisions TWIN bit à bit, trois contrôles de minuit UTC avec futur modifié et trou forcé, causalité des champs et deux sorties identiques. Rejouer depuis le cache : `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python replay.py`. Aucune réserve ni publication par cas.
