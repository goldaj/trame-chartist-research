# GRAM : une même moitié n’est pas une simultanéité

Les premiers chocs de deux voies peuvent arriver dans l’une des huit cases, ou manquer. Sur les 64 états où les deux chocs sont présents, 32 partagent une moitié mais **24 sur ces 32 ne partagent pas la même case**. Ce sont des comptes exhaustifs de fixtures uniformes, pas des probabilités estimées sur un marché.

| Extension du masque de présence (2 bits maximum) | Ordre ou égalité (sur 81) | Premier choc en seconde moitié (sur 80) | Écart ≤1 case (sur 64) |
|---|---:|---:|---:|
| Moitié de chaque voie | 49 | 80 | 0 |
| Ordre des premiers chocs | 81 | 0 | 8 |
| Moitié du premier + égalité exacte | 25 | 80 | 8 |

Chaque valeur compte une réponse certaine à partir du token, pas une réponse estimée. L’ordre est compté comme déterminé si une voie seule est présente, ou nul si les deux manquent. La troisième ligne ne sait pas qui vient d’abord quand les deux chocs diffèrent, mais certifie l’écart d’au plus une case quand ils sont simultanés. Voir les collisions dans le [JSON](metrics.json), dont (cases 0,0) et (cases 0,1) ayant les mêmes deux demi-horloges mais un ordre différent.

Résultat de capacité : quand les deux chocs existent, ordre/égalité × moitié de tête produit six combinaisons faisables (les trois états d’ordre dans chacune des moitiés). Deux bits ont seulement quatre valeurs ; **au moins trois bits sont nécessaires** pour récupérer les deux réponses pour tous les états, indépendamment du choix du code. Pour un futur token multivoies, s’il manque la précision nécessaire, garder l’incertitude au lieu de déclarer artificiellement une simultanéité. Aucun ordre réel, délai de réception ou score de marché n’est déduit.

[Protocole](PROTOCOL.md), [fixtures et code](check.js) (`node check.js`). Aucune donnée privée ou réservée, aucune prévision.
