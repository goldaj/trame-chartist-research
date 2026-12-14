# Identité des dissidents : les signatures reviennent, mais ne suffisent pas

Même menu natif, 26 279 heures / 1 095 jours de MONITOR 2019–21. Apprentissage figé sur les clôtures disponibles avant MONITOR 2017–18. Une nouvelle branche peut être prise à chaque origine, en fonction de son vote actuel. Le nombre de signatures MONITOR est 77/45 et **18 656/18 673 heures** et **723/737 jours** de désaccord ont une signature déjà vue en TRAIN.

| Règle | H+1 | J+1 |
|---|---:|---:|
| CUT/TWIN | 55,964 % | 55,062 % |
| Table avec identité exacte des voix | 55,742 % | 53,105 % |
| Nombre de voix | 55,964 % | 53,285 % |
| Lissage de Hamming | 55,964 % | 53,770 % |
| Majorité | 55,957 % | 55,318 % |
| **Maximum rétrospectif avec identité et signe du repère** | **56,202 %** | **57,490 %** |
| Maximum rétrospectif avec seulement nombre et signe | 55,986 % | 55,509 % |
| Choix rétrospectif distinct pour chaque origine | 87,622 % | 85,892 % |

Les maxima du bas connaissent les réponses : ils ne prédisent rien. **La même signature résume souvent des situations où il faudrait prendre des décisions opposées.** Même laisser une table omnisciente affecter un signe à chaque motif ne permet pas 60 % sur ce lot. Ce n'est pas une borne pour un routeur qui voit d'autres variables au même instant. La règle causale exacte perd 62 corrections nettes à H+1 (248/310) et 19 à J+1 (52/71), avec IC95 % des gains par mois [−0,415 ; −0,032] et [−4,073 ; −0,032] points. La bonne suite est de distinguer causalement les cas **à l'intérieur** d'un motif, pas de réapprendre une table plus fine sur le même lot.

Fixtures codage/noyau, séparation temporelle et empreintes passées. Aucun 2022–26 ni diffusion unitaire. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python valid_full_disagreement_signature.py RACINE MANIFESTE.json SEUILS_NATIFS.json`.
