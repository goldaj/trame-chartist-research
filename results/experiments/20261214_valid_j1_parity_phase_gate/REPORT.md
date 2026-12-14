# VALID · L’horloge et la synchronie BTC/ETH ne choisissent pas la bonne parité

Le sélecteur apprend sur **101 jours de désaccord en 2020**, avec les tables déjà ajustées sur 2019. Il est testé sur les **77 désaccords de 2021** (364 jours au total), avec les tables réajustées sur 2020 sans les réponses 2021. Pas de cadence de bascule imposée : il choisit à chaque nouvelle origine. Dans l’ablation qui retombe sur TWIN quand les deux tables sont d’accord :

| Bras | Précision équilibrée | Corrections / nouvelles erreurs |
|---|---:|---:|
| TWIN | 55,838 % | — |
| Toujours parité normale si désaccord | 55,289 % | 21 / 23 |
| Toujours tables croisées si désaccord | 52,809 % | 11 / 22 |
| Choix via horloge | 53,860 % | 22 / 29 |
| Choix via synchronie | 51,930 % | 15 / 29 |
| Oracle des désaccords (réponses connues) | 64,610 % | 32 / 0 |

Le plein vote de la parité normale reste **59,357 %** : les jours où les deux votes sont identiques contribuent **34 réparations pour 19 nuisances**, tandis que les désaccords en retranchent deux au compte net. Restituer ce vote commun dans les routeurs les monte à 57,929 % (horloge) ou 55,999 % (synchronie), tous deux sous la parité normale. Cette séparation évite de donner au sélecteur un crédit qui appartient au vote commun. Aucun gain du choix au cas par cas, ni réserve ouverte. `early.py RACINE ZIP_Q4 REST ARTEFACT_2020`, `later.py RACINE ZIP_JUIL2021 ARTEFACT_2021`, puis `gate.py ARTEFACT_2020 ARTEFACT_2021`. Les artefacts par origine restent privés.
