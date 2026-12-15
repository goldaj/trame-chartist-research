# BTC J+1 : les transitions du chemin ne battent pas le premier sélecteur

Sur les mêmes désaccords, remplacer les deux marges de confiance par l’écart d’activité et le contraste des demi-journées ne change pas la précision équilibrée du routeur : **57,363 % en 2020 et 55,698 % en 2021**, contre **56,652 % et 55,698 %** pour TWIN (366 et 365 jours). Il choisit pourtant des décisions différentes : en 2020, **4 réparations / 1 dégradation** au lieu de **3 / 0** ; en 2021, **8 / 8**. Celui fondé sur les marges a un Brier légèrement meilleur les deux années.

À nombre de bascules identique, **54/256** contrôles 2020 et **44/256** en 2021 atteignent ou dépassent le résultat. Ce ne sont pas des p-valeurs, mais aucun gain distinct du choix des bascules ne se réplique. IC mensuels appariés transitions vs TWIN : [−0,483 ; +1,951] puis [−1,888 ; +1,751] points. La meilleure suite est d’essayer un autre type d’information, pas d’augmenter le nombre de demi-journées du même token.

UTC, seuils et rejeu des marges vérifiés ; pas de réserve ni de score individuel. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py`.
