# BTC J+1 : adapter le seuil à la classe déplace peu de décisions

Aucun nouveau fit après le rejeu du routeur de marges. La règle initiale choisit le résumé si le score projeté est positif ; la règle pondérée le choisit si le score dépasse 2π−1, où π est la fréquence TRAIN de la classe proposée par le résumé dans toute la cohorte historique. La fréquence haussière correspondante est de 53,67 % puis 54,20 %. Ce changement serait justifié pour un score correctement calibré ; ce n’est pas garanti pour le ridge.

| BA BTC/USD lendemain | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Routeur initial | 57,363 % | 55,698 % |
| Routeur au seuil par classe | 57,126 % | 56,006 % |
| Mêmes nombres de bascules, rang de score brut | 57,126 % | 56,527 % |

La règle pondérée ne change que **1 et 5 décisions** par rapport au routeur initial. En 2021 elle répare **7** cas et ajoute **6** erreurs sur 13 bascules (IC apparié vs TWIN [−1,111 ; +1,703] point) ; le témoin budget égal en répare 8 et en dégrade 5. Ce témoin sélectionne le nombre de bascules sur l’année évaluée et n’est pas un seuil prospectif. Aucun gain du seuil n'est reproduit.

Autre objet, le [menu élargi](../20261215_valid_scaled_family_repair_union/REPORT.md) : même en connaissant les réponses, en 2021 le menu pertes + résumé atteint **60,899 %**, avec une marge de **3 déviations** de l’oracle au maximum ; **5** après ajout des témoins, plafond **61,448 %**. Les deux classes ont 178 et 187 jours. Les plafonds ne sont pas des scores mesurés du sélecteur. Aucun accès à la réserve ni résultat unitaire. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py`.
