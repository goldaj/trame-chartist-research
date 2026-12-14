# La cascade horaire ne se transfère pas quand on réapprend le routeur de mois en mois

Même menu et caractéristiques qu’au [premier essai](../20261214_valid_d1_hourly_vote_cascade/REPORT.md), sans nouveau choix de paramètres, mais entraînement expansif avec cibles terminées avant le début de chaque mois.

| Routeur | Avril–juin 2021, 89 dates | Juillet–décembre 2021, 178 dates |
|---|---:|---:|
| TWIN | 60,153 % | 55,738 % |
| Contexte quotidien seul | 58,240 % | 53,450 % |
| Cascade horaire → jour | 62,219 % | 52,793 % |
| Même cascade décalée de 7 jours | 66,301 % | 51,011 % |

Au printemps, **62,219 %** pour la cascade veut dire **10 réparations, 10 dégradations** (le score par classes pondère différemment ces cas), exactement le P95 du placebo, et le témoin retardé est meilleur. TWIN seul est déjà à **60,153 %** sur ce trimestre. À la seconde moitié de 2021, la cascade ne conserve pas le gain : 3 réparations / 8 dégradations, AUROC 0,483, contre 12/10 dans l’ancien test à entraînement initial fixe. Avril–juin faisait partie de ce précédent TRAIN ; juillet–décembre est le même lot de test. **Ni période indépendante ni seuil établi.**

Le contraste est surtout une preuve de fragilité du routage, pas une raison de retenir le chiffre isolé ou de basculer a posteriori d’un régime à l’autre. Prochaine piste : découper un autre lot exploratoire avec des prédictions de tous les experts gelées avant ses labels, en documentant le recouvrement, ou développer un signal réellement indépendant.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). Rejeu : mêmes arguments que [la cascade initiale](../20261214_valid_d1_hourly_vote_cascade/REPORT.md). Aucun changement du seuil, aucune valeur source ni réserve ouverte.