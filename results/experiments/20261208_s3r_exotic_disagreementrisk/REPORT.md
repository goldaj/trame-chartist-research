# H1-708 DISAGREEMENTRISK — arbitrer seulement les désaccords documentés

**L'arbitre prudent n'améliore pas CUT.** Ajuster les changements sur les désaccords antérieurs, en tenant compte du sens initial et de sa confiance, ne provoque que 25 changements sur 43 800 origines : 10 corrections et 15 dégradations.

| Variante | Équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| CUT | 55,714 % | 0,245642 | 0 / 0 |
| Vote strict, seuil 4 sur 6 | 55,749 % | 0,245640 | 173 / 156 |
| Taux brut | 55,591 % | 0,245675 | 314 / 353 |
| Prudent, sans strate de confiance | 55,701 % | 0,245646 | 11 / 16 |
| Prudent, avec strate de confiance | 55,701 % | 0,245645 | 10 / 15 |

Écart prudent vs CUT −0,013 point, IC mensuel 95 % [−0,027 ; −0,002]. Sortir de l'arbitrage dans presque tous les cas limite les dégâts mais ne les efface pas. Sur les 25 décisions, 24 viennent de H1-702 et une de H1-707, toutes à faible confiance CUT. Le vote est un témoin nominal : le contraste principal préspécifié concernait l'arbitre prudent, pas un test de promotion du vote face à CUT. Les cinq modèles restent ceux choisis sur leur numéro de cycle, sans retenir rétrospectivement le meilleur score de chaque cycle.

Le seuil de réussite d'un flip est la fréquence historique de sa classe opposée, car le gain et le tort ne pèsent pas la même chose quand l'exactitude est équilibrée. Les 720 heures et la borne Wilson sont un filtre, pas une preuve indépendante. Un label tombant à t−2h reste exclu, comme tous les labels ultérieurs.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/disagreementrisk_h1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine contenant les archives : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.disagreementrisk_h1 sortie`. Vérifié : mutations des labels futurs, repli sans avantage démontré, alignement exact des archives. Deux replays exacts (0,50 et 0,45 s). Aucun réentraînement, aucune réserve 2022–26, aucun ordre ni conclusion de rentabilité.