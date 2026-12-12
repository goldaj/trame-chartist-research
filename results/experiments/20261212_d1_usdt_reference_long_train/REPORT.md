# J+1 — 1 063 jours d'entraînement USDt réduisent la perte sans battre TWIN

[Protocole](PROTOCOL.md) 58e3056. Précontrôle UTC officiel : réussite, garde de coupure exacte. Le bras long utilise 1 063 origines 2017–2019, contre 60 pour le bras court, et reste gelé dans les deux années. Scores de précision équilibrée.

| Même lot par ligne | TWIN | Joint USDt long | Calendrier long | Retard 7 j long | Joint court |
|---|---:|---:|---:|---:|---:|
| 2020, 366 jours | 56,652 % | 56,132 % | 57,257 % | 56,178 % | non applicable |
| 2021, 365 jours | 55,698 % | 53,894 % | 55,095 % | 55,444 % | 52,445 % |

Sur 2021, +1,45 point face au court, intervalle apparié par mois 95 % **[−1,99 ; +4,81]** ; mais −1,80 point face à TWIN **[−3,54 ; −0,18]**, 5 erreurs corrigées contre 12 nouvelles (court : 20 contre 31). Le Brier long joint à 0,249681 contre 0,249911 pour TWIN suggère un léger déplacement des probabilités, pas une amélioration des décisions. La variation seule ne change aucune direction dans les deux années. Sur 2020 le joint long recule de 0,52 point face à TWIN (5 corrections, 9 nouvelles erreurs). Pas de candidat retenu.

À rapprocher du [changement de régime en points de base](../20261212_valid_usdt_reference_regime_shift/REPORT.md), sans lui attribuer causalement la perte. Dépendance possible de l'agrégat aux paires BTC, vintages et première diffusion non identifiés. Exécution mono-CPU avec `PYTHONPATH` pointant sur le clone puis `python check.py` depuis un dossier voisin des deux caches documentés dans le script ; fixings et série BTC épinglés par SHA, scores seulement dans stdout. Réserve fermée.
