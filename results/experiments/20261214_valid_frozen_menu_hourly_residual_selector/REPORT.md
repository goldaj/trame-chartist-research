# Les erreurs horaires passées ne guident pas assez le sélecteur

| À seuil 0,50 | H+1 (26 279 h) | J+1 (1 095 j) |
|---|---:|---:|
| CUT/TWIN appariés | 55,964 % | 55,062 % |
| Désaccord, marge, signe | 55,707 % | 55,403 % |
| + chemin horaire prix/décisions | 55,676 % | 52,942 % |
| + erreurs horaires déjà closes | 55,685 % | 53,015 % |

Le dernier bras change 1 914 heures (933 corrections, 981 dégradations) et 297 jours (139/158). Le seuil 0,65 aurait éteint les corrections horaires, mais les trois seuls changements quotidiens sont tous des erreurs. Le petit avantage du témoin J+1 sans données horaires (8/4) recoupe le résultat antérieur, et n'est pas une nouvelle validation. L'erreur reste peu bien classée même à l'intérieur des désaccords : AUC 0,530/0,524 avec les erreurs passées. Pas de promotion.

Les mêmes dix branches plus le repère reproduisent le vote publié avec les seuils natifs, dont les seuils par ligne des branches PortfolioBudget et RelayGate. Règlement de chaque cible horaire observé au moins une heure avant la décision. Les fenêtres manquantes et l'unanimité conservent le repère ; 20 226 h / 963 j appariés pour évaluer le classement des désaccords en MONITOR, sans réentraînement ni choix de seuil sur ce segment. Trois fixtures UTC passées. Rejeu `OPENBLAS_NUM_THREADS=1 python replay.py RACINE_DES_EXPORTS_FIGÉS`, empreintes dans le code. Pas de réserve ni de sorties par ligne.
