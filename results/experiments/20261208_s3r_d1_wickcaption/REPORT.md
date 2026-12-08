# D1-619 WICKCAPTION — les mèches comme information auxiliaire du code

**Aucun gain de direction ni de compression** contre les témoins pertinents. Sur 7 304 corps déjà observés en fin de fenêtre, fournir la mèche au décodeur ne bat pas le code sans mèche : **1,612 contre 1,509 bit par corps** ; reconstruction MAP 42,58 % contre 42,94 %. La lecture à mèches permutées donne 1,636 bit et 41,42 %. Le vrai couplage vaut donc mieux que le faux pour coder mais la table locale à trois catégories, sur seulement 12 observations, coûte plus qu'elle n'apporte face au code marginal. Ce n'est pas une prédiction d'un corps encore inconnu en temps réel.

| Variante | J+1 équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 / 0 |
| Marges seules | 53,597 % | 0,247772 | 71 / 87 |
| Code sans mèche | 53,707 % | 0,247362 | 131 / 144 |
| Mèches décalées | 53,801 % | 0,247814 | 116 / 126 |
| Vrai couplage | 53,775 % | 0,247254 | 142 / 155 |

1 826 origines D1 (1 706 ajustées). Écart vrai couplage vs TWIN −0,746 point, IC mensuel 95 % [−2,398 ; +0,976] ; vs témoin décalé −0,026 [−1,667 ; +1,676]. Brier légèrement meilleur à titre descriptif, aucun résultat confirmatoire. Les quatre corps d'un suffixe ne sont pas quatre cibles quotidiennes. Piste distincte si reprise : estimer une table partagée sur du TRAIN antérieur plutôt que 12 cas, sans confondre ce nouveau protocole avec le résultat de celui-ci.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/wickcaption_d1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.wickcaption_d1 sortie`. Vérifié : probabilités normalisées, dépendance synthétique, figement du préfixe et mutation future. Deux replays exacts (0,63 et 0,57 s) sur JSON et archives privées. Pas de réserve 2022–26, ordres ni rentabilité.