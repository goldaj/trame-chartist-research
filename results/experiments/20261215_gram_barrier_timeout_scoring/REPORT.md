# GRAM : « expiration » peut faire monter le score sans rendre la direction prévisible

[Protocole](PROTOCOL.md) · [rejeu](check.js) (`node check.js`) · [comptes](metrics.json). 6 561 trajectoires synthétiques, même nombre de prévisions et même clôture pour tous les seuils.

| Seuil | Top-1 du témoin qui répond toujours « expiration » | Part des directions de clôture non nulles couvertes par un franchissement | Accord de sens après sélection des franchissements |
|---|---:|---:|---:|
| Fixe 1 | 1,23 % | 100,00 % | 83,87 % |
| Fixe 2 | 50,62 % | 61,29 % | 100,00 % |
| Fixe 3 | 85,19 % | 19,35 % | 100,00 % |
| Adaptatif | 50,98 % | 52,21 % | 87,41 % |
| Rotation à budget égal | 50,98 % | 52,21 % | 87,41 % |

Le top-1 peut atteindre **85,19 %** en ne prévoyant aucun sens ; la précision équilibrée sur les trois classes du témoin reste **33,33 %**. Les 100 % d’accord de sens ne sont pas des prévisions : ils utilisent le franchissement futur et ne couvrent que 19,35 % des clôtures non nulles pour le seuil 3. La rotation reproduit exactement l’adaptatif sur ce corpus conçu sans lien passé-futur.

Pour TRAME : rapporter séparément exactitude brute du token, moyenne par classe, échéances non franchies et cible de direction fixe sur le support complet. Ne pas traiter une adaptation qui change seulement la fréquence du token neutre comme une amélioration directionnelle. Pas de score de marché ; réserve 2022–2026 fermée.
