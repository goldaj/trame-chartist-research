# Horloge de masse : des tokens valides séparément peuvent être incompatibles ensemble

584 configurations ordonnées de 1 à 3 paquets par taille. Les bornes individuelles ne suffisent pas, même après conservation de la masse positive totale :

| Taille | Vecteurs réels cumulés (par configuration) | Faux possibles par bornes individuelles | Encore faux après conservation | Encore faux après bornes de tous intervalles contigus |
|---|---:|---:|---:|---:|
| 2 | 2 208 | 9 486 | 1 106 | 0 |
| 3 | 1 251 | 1 962 | 36 | 0 |
| 4 | 976 | 1 026 | 0 | 0 |

Exemple taille 2 : paquets [0+,1−], [1+,1−], [2+,2−]. Les positives `[0,0,2,1]`, fragment compris, respectent chaque borne et le total 3. Pourtant la réunion des **deux premiers tokens** couvre entièrement le deuxième paquet, qui contient une positive : y mettre zéro est impossible. En conséquence, un décodeur ne doit pas engendrer indépendamment deux tokens ambigus qui partagent un paquet.

**Certificat général.** Relier chaque paquet à ses tokens intersectés par capacité égale au nombre d'unités en commun, imposer le stock positif de chaque paquet et la demande positive de chaque token. Un flot entier qui sature toutes ces demandes est nécessaire ; il est suffisant car on peut placer les unités positives dans les intersections disjointes à concurrence des capacités, puis remplir le reste en négatifs. Le contrôle par flot concorde exactement avec les permutations sur tout le banc. La suffisance des seules bornes contiguës reste empirique dans ce périmètre, pas une preuve générale. Miroir vérifié, aucun ordre de transaction déduit, aucun test de marché. Reproduction : `node joint_mass_token_feasibility.js`.
