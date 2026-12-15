# VALID : le consensus de deux codages du volume ne passe pas 60 %

Retenir la prévision alternative seulement lorsque les deux géométries du **même token** contredisent TWIN dans le même sens. Règle décidée avant calcul, et possibilité de changer à chaque origine. Sur les trois années, elle garde 127 des 132 bascules de la variante signée ordinale. Ce n’est donc pas un autre menu d’algorithmes à part entière.

| Année | TWIN | Ordinal | Consensus | Réparations / dégradations du consensus | Oracle libre des trois |
|---|---:|---:|---:|---:|---:|
| 2019 | 52,50 % | 51,70 % | 52,00 % | 26 / 27 | 59,76 % |
| 2020 | 56,65 % | 60,055 % | 59,82 % | 23 / 10 | 63,02 % |
| 2021 | 55,70 % | 55,68 % | 55,42 % | 20 / 21 | 61,72 % |

En 2020, l’accord des codages retire une correction et aucune dégradation. Borne inférieure 95 % par mois : **56,73 %**. Le témoin trié sur la marge, même budget trimestre et classe prédite, obtient exactement la même précision équilibrée que le consensus dans chaque année (sans être un routeur causal, car le nombre de places est fixé après constat sur le trimestre). 249/512 témoins aléatoires égalent ou dépassent le consensus en 2019, 512/512 en 2020 et 2021. Aucun résultat de routeur ne se confirme en dehors de 2020. Brier et bornes par année dans les métriques.

Point « oracle d’abord » : ajouter le recodage empirique à TWIN + ordinal ne fournit **aucune** nouvelle correction en 2019 ou 2020 et une seule en 2021 (+0,28 point rétrospectif). Les plafonds à choix libre emploient les réponses, et ne justifient pas de promouvoir deux décodages de la même grammaire au rang de familles différentes. La prochaine extension de menu doit donner de nouveaux cas corrects, et pas seulement des symboles redessinés.

[Protocole](PROTOCOL.md), [code](check.py), [résultats agrégés](metrics.json). Rejouer avec les entrées gelées de l’ablation D1 précédente, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py`. Ni résultat individuel ni réserve 2022–26.
