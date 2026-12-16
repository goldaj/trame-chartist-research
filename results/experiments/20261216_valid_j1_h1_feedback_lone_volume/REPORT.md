# VALID — Les erreurs horaires récentes n’indiquent pas quand écouter le dissident à J+1

| Règle, même 366/365 jours et repli TWIN hors désaccord isolé | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Résidus des 24 dernières heures closes | 55,533 % | 52,997 % |
| Résidus de la fenêtre précédente (témoin) | 56,178 % | **56,286 %** |
| Directions réalisées sans modèle | 55,533 % | 53,532 % |
| Probabilités horaires seules, moins leurs seuils | **56,738 %** | 55,965 % |
| Suivre toujours l’expert seul | 55,059 % | 54,936 % |

En 2021, les résidus récents captent **7 sur 18** réparations possibles, mais font **17 erreurs nouvelles**. Le témoin plus ancien récupère **11/18** et crée **9** erreurs, sans répéter le gain sur 2020 (écart 2021 par mois [−2,835 ; +3,913] points). Le solde des probabilités horaires seul donne +0,086/+0,267 point par rapport à TWIN, mais ses intervalles incluent zéro et il ne corrige en net que 0 puis 1 jour. Il n’y a pas de raison de choisir la fenêtre retardée d’après ces deux lots.

Les 48 clôtures H1 vérifiées sont avant, et non après, le minuit J+1 de prévision. UTC et les bornes des 6/18 corrections ex post reproduits. Modèles gelés, aucun seuil retouché ni période réservée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
