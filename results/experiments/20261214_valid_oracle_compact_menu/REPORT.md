# VALID — peu de branches suffisent pour le plafond, pas pour le vote

Même [registre gelé](../20261214_valid_oracle_first_frozen_pool/registry.json), aucune nouvelle variante. La recherche gloutonne ajoute la branche qui couvre le plus d'erreurs anciennes encore non couvertes ; c'est une description **après** lecture des réponses, pas une sélection exploitable ni une preuve de taille minimale.

| Branches en plus du repère | H+1 oracle tout historique | J+1 oracle tout historique | H+1 oracle 2019–21, branches retenues sur 2017–18 | J+1 oracle 2019–21, branches retenues sur 2017–18 |
|---:|---:|---:|---:|---:|
| 2 | 88,921 % | 85,380 % | 87,587 % | 84,397 % |
| 4 | 90,939 % | 92,109 % | 89,516 % | 89,160 % |
| 8 | 91,998 % | 95,576 % | 90,307 % | 92,262 % |
| 16 | 92,467 % | 97,068 % | 91,045 % | 95,036 % |
| 32 | 92,625 % | 97,500 % | 91,258 % | 95,928 % |

Avec 32 branches choisies sur la tranche initiale, les sous-menus aléatoires de même taille plafonnent en médiane à **64,959 % H+1** et **84,537 % J+1** sur la tranche suivante. Il existe donc des branches particulièrement complémentaires au sens du **menu**. Cela peut encore refléter une opposition systématique entre bras, pas un signal utilisable. Le vote de ces 32 branches, sans les réponses, donne **55,961 % et 54,845 %**, face aux références appariées **55,964 % et 55,062 %**. La stabilité du plafond n'a pas rendu le bon choix automatique. La tranche 2019–21 a déjà servi à la recherche, donc ce n'est pas une validation indépendante du choix des branches.

À auditer avant d'élargir : provenance et famille des branches dominantes, fraction de prédictions presque opposées, contribution sur les deux classes, et résultat si les variantes apparentées ne comptent qu'une fois. Ne tester un routeur prospectif qu'après cet audit, avec retours effectivement connus à l'origine. Pas de score confirmé, de réserve ouverte, de valeur par cas ni de nouvelle infrastructure.

Reproduction : `python valid_oracle_compact_menu.py ../20261214_valid_oracle_first_frozen_pool/registry.json` depuis la racine des sorties gelées (avec les deux lecteurs dans le chemin Python). Identifiants admis et résultats complets dans `metrics.json`.
