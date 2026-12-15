# GRAM : 512 témoins ne valent rien si le score ne peut pas varier

Un budget imposé dans chaque strate (par exemple mois × direction initiale) fixe le nombre de points que le témoin peut retourner. Deux mécanismes peuvent rendre le résultat totalement déterministe : le budget vaut zéro ou prend toute la strate ; ou toutes les options de la strate ont le même gain. Le nombre de sélections distinctes ne suffit pas à diagnostiquer ce cas.

| Fixture | Sélections différentes | Scores différents | Variance de la somme |
|---|---:|---:|---:|
| Budgets verrouillés | 1 | 1 | 0 |
| Gains homogènes par strate | 18 | 1 | 0 |
| Trois strates hétérogènes | 72 | 8 | 2,2708 |

Dans la troisième fixture, la probabilité exacte d’un score au moins égal à 2 est **23/72**, et non un huitième : les scores n’ont pas tous la même multiplicité. Dans les deux premières, lancer plus de tirages ne crée aucune information. La variance de la somme d’une strate à prélèvement aléatoire sans remise est `n × (N−n)/(N−1) × variance population`; s’additionne pour des strates tirées indépendamment. Le test vérifie l’égalité exacte (tolérance numérique) entre cette formule et l’énumération.

À ajouter aux futurs contrôles : consigner le nombre de strates effectivement libres, leur variance et l’étendue des scores du témoin avant d’interpréter une fréquence. Par exemple, [le filtre d’âge J+1](../20261215_valid_d1_router_evidence_age/REPORT.md) a 512 témoins qui égalent ou dépassent son résultat, mais ce seul compteur ne dit pas si c’est une vraie défaite ou une comparaison presque verrouillée. Ce cycle n’a pas réévalué ce lot. Interpréter le test de shuffle comme diagnostic conditionnel à ses strates, pas comme preuve qu’une règle marche hors échantillon.

[Protocole](PROTOCOL.md), [fixtures et code](check.js) (`node check.js`), [distribution exacte](metrics.json). Aucun cours, score marché ou réserve.
