# Atteindre 60 % aux deux horizons est plus exigeant qu’à un seul
[Protocole](PROTOCOL.md) · [Calcul](sizing.js). Si chaque horizon a 80 % de chances de passer, le taux de succès **des deux** n'est garanti qu'à 60 % par la borne de l'union (64 % s'ils sont indépendants). Viser 90 % marginalement donne un minimum théorique de 80 % ensemble (81 % sous indépendance). Les résultats de BTC se chevauchent entre horizons : l'indépendance n'est pas affirmée.

| BA vraie supposée | N par horizon pour 90 % de puissance, D=1 | N si D=2 |
|---|---:|---:|
| 62 % | 5045 | 10089 |
| 63 % | 2219 | 4437 |
| 65 % | 780 | 1559 |

Cette approximation suppose des classes équilibrées et les deux rappels égaux, avec facteurs de variance hypothétiques. Elle ne modifie pas le contrôle effectif par blocs. Pour revendiquer **les deux** sur deux tests primaires préspécifiés de niveau 5 %, un succès conjoint à tort implique le rejet de l'au moins une hypothèse nulle vraie ; la probabilité est donc au plus 5 %. Ce raisonnement ne marche pas si l'on revendique au choix un seul horizon ni si l'on essaie plusieurs modèles ou dates d’arrêt sur la même évaluation. Aucun prix, aucun score et réserve intacte.