# J+1 — Or et compensation d'inflation : direction inférieure à TWIN

[Protocole](PROTOCOL.md) 73505b8. Même recette que [le premier pilote or/taux](../20261212_d1_real_yield_gold_interaction/REPORT.md), avec un troisième argument : dossier contenant les CSV Treasury 2020 et 2021 dans leurs noms annuels. Dates nominales/réelles identiques, SHA vérifiés, précontrôle UTC et préfixe réussi. 66 jours TRAIN, 350 appariés avec repli sur 15 des 365 cibles 2021, cadre non confirmatoire.

| Bras sur 350 jours | BA | Brier |
|---|---:|---:|
| TWIN | 56,356 % | 0,249367 |
| PAXG seul | 55,212 % | 0,249335 |
| Δ réel seul | 54,918 % | 0,249585 |
| Δ réel × or (réplique) | 55,507 % | 0,249627 |
| Δ compensation seul | 52,075 % | 0,249038 |
| Δ compensation + or | 52,680 % | 0,248993 |
| Δ compensation × or | 52,647 % | 0,248763 |
| Δ compensation × or retardé | 52,631 % | 0,249571 |

Le primaire répare 22 décisions et en dégrade 35 : −3,709 points, intervalle mensuel descriptif [−8,334 ; +0,875] ; repli sur le pli complet 52,141 % vs 55,698 %. Le meilleur Brier du primaire ne suffit pas à sauver sa direction, et sa différence de BA avec l'additif/retard reste compatible avec zéro. La source ne couvre pas plus d'entraînement, la porte est simulée et l'or est PAXG/USDT brut. Aucune valeur brute ni ordre. Agrégats Binance pour recherche non commerciale [CC BY-NC-SA 4.0](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Réserve fermée.
