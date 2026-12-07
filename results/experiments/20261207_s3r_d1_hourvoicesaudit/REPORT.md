# D1-353 · HOURVOICESAUDIT : CUT seul explique aussi bien le petit gain brut

Le bras de D1-352 à 54,970 % a été reproduit exactement sur son masque original. Sur le masque commun avec les données de la semaine précédente (1 813 jours couverts sur 1 826), l’agrégation des votes ne bat pas la fraction haussière du seul CUT H1. Aucun paramètre ni seuil n’a été changé.

| Bras (1 826 jours) | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Moyenne de CUT horaire seule | 54,919 % | 0,247782 |
| Les trois marges du comité | 54,817 % | 0,247789 |
| Dissidence seule | 54,461 % | 0,247739 |
| Trois marges de la semaine précédente | 53,588 % | 0,247705 |

Le comité fait **+0,297 point** sur TWIN (IC descriptif [−0,393 ; +1,028]) mais **−0,102 point** contre CUT seul (IC [−0,444 ; +0,247]). Il corrige 18 directions et en dégrade 13. Le point positif se concentre en 2018 et 2019 par compte de réparations nettes, pas une preuve par année. Le témoin à une semaine est inférieur en direction, mais le contraste ne passe pas la borne corrigée préspécifiée, et son Brier est nominalement meilleur. Le pont entre horizons est une hypothèse simple, pas une amélioration démontrée ni une raison de retenir le comité.

[Code](../../../research/token_grammar/hourvoicesaudit_d1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Deux répliques identiques, aucun détail par origine publié. Réserve fermée.