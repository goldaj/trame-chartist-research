# J+1 : proche du seuil n’est pas synonyme d’erreur

Référence TWIN 54,521 %, 1 826 jours cibles 2017–2021. Une origine est la veille de la première cible, donc le 31/12/2016. Répartition :

| Marge absolue au seuil | Jours | Erreurs | Plafond sans aucune nouvelle erreur | Part du poids des erreurs du masque à corriger pour 60 % |
|---|---:|---:|---:|---:|
| ≤1 point de probabilité | 478 | 212 | 66,05 % | 47,54 % |
| ≤2 points | 878 | 390 | 75,62 % | 25,97 % |
| ≤5 points | 1 681 | 775 | 96,66 % | 13,00 % |

Ces plafonds ne sont pas des scores. À ≤2 points, poids d’erreurs **21,10 points** contre **22,20** pour le témoin médian apparié par mois et signe prédit (quantiles 21,26–23,36). Aucun enrichissement démontré sur les trois bandes. Avec 212 erreurs au voisinage le plus étroit, le quota de corrections nettes est en outre substantiel : 47,54 % du poids, et plus dès que le routeur dégrade des prédictions justes.

Conclusion : ne pas confondre facilité de faire bouger la décision et capacité à détecter une erreur. Tester une marge uniquement comme contrainte de sécurité ou comme témoin, pas comme preuve d’un routeur utile. Aucun fit ni réserve ouverte.

[Protocole](PROTOCOL.md) · [Code](d1_twin_margin_error_budget.py) · [Mesures](metrics.json).