# GRAM — L’horloge des désaccords change la mémoire utile
Deux experts partagent la même décision sur 70 % des origines. Seuls les désaccords apportent une information sur celui qu’il faut suivre. Le banc synthétique fixe à 70 % la probabilité que l’expert favorisé par le régime ait raison sur un désaccord. Le routeur vote à partir des réponses **déjà closes**, sans voir la réponse du prochain désaccord.

| Probabilité que le régime reste le même entre deux désaccords | Mémoire 1 | Mémoire 3 | Mémoire 7 | Mémoire 15 |
|---|---:|---:|---:|---:|
| 60 % | **51,60 %** | 50,97 % | 50,60 % | 50,40 % |
| 75 % | **54,00 %** | 53,34 % | 52,25 % | 51,48 % |
| 90 % | 56,40 % | **57,40 %** | 56,82 % | 54,92 % |
| 98 % | 57,68 % | 60,48 % | 62,75 % | **63,22 %** |

Table sur les désaccords uniquement, calcul exact, expert fixe = 50 %. Même les **63,22 %** du cas le plus persistant deviennent **57,47 %** sur toutes les origines avec la fréquence d’accord fixée et 55 % sur les accords (témoin fixe total 53,50 %). Ce sont des taux de succès synthétiques, non la précision équilibrée TRAME. Le chiffre de 70 % est une hypothèse illustrative sur le régime, pas une estimation de marché.

Conséquence testable : mesurer l’âge en **nombre de désaccords réellement résolus**, en plus du nombre de jours, et comparer à budget d’information égal. Une longue mémoire peut noyer un régime court ; elle devient utile lorsque les erreurs d’un même expert persistent. Rien ici ne prouve quel régime existe sur BTC. [Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](metrics.json).
