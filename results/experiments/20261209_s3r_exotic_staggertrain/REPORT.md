# H1-842 · STAGGERTRAIN

**Les minutes décalées aident face à un entraînement :00 de taille et sélection identiques, sans battre CUT ni dépasser clairement une seule phase par heure.** Même grammaire MOMENTSEAM sur 30 minutes closes, même durée et direction à prédire sur les 60 minutes suivantes. On apprend aux minutes :00/:15/:30/:45 mais on ne note que les **43 800 origines :00** habituelles, dont les mêmes **31 597** fermetures. Aucun masque sur les autres phases n’a été utilisé en MONITOR. Les quatre dernières cibles du TRAIN sont strictement avant l’embargo ; aucune réserve ouverte.

En TRAIN long, parmi **34 302 groupes horaires** complets aux quatre phases, **2 518** ont la grammaire fermée aux quatre et constituent le support commun. On passe de **2 518 à 10 072 étiquettes**, à poids total inchangé ; elles ne sont pas indépendantes. Les labels de deux phases adjacentes divergent environ **29 %** du temps dans ces groupes. Au moins une phase diffère de :00 dans **1 559 groupes** (61,9 %). Aucun écart entre la cible :00 reconstituée à la minute et la cible H1 canonique des groupes complets. Le TRAIN court retient 1 357 groupes, 5 428 étiquettes potentielles.

| Entraînement | BA histoire courte | BA histoire longue |
|---|---:|---:|
| CUT | 55,714 % | 55,714 % |
| :00 seulement, support commun | 55,482 % | 55,508 % |
| Quatre copies de :00, poids total 1 | 55,482 % | 55,508 % |
| Une phase prédéfinie par heure, même nombre de lignes | 55,690 % | 55,711 % |
| Quatre phases différentes, poids total 1 par heure | 55,681 % | 55,679 % |
| MOMENTSEAM original, tous ses :00 fermés hors support restreint | 55,662 % | 55,676 % |

Le témoin dupliqué reproduit exactement les décisions (:00, erreur des probabilités < 10⁻¹⁵). TRAIN long à quatre phases : **+0,170 point** contre :00 sur les mêmes groupes (IC mensuel apparié [ +0,058 ; +0,293 ], borne corrigée +0,016 ; 474 corrections, 401 dégradations). Face à une seule phase assignée par heure : **−0,033 point**, IC [−0,104 ; +0,042]. Face à CUT : **−0,036 point**, IC [−0,117 ; +0,048]. Cette étude ne permet pas de dire que quatre exemples chevauchants sont meilleurs qu’un seul exemple ; elle illustre un possible bénéfice de varier la minute de départ dans cette grammaire et ce support sélectif. Aucun modèle n’a été choisi sur ce lot. Ce n’est pas une nouvelle grammaire.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/staggertrain_h1_842.py), [Brier et agrégats](metrics.json). Deux répliques identiques des métriques et sorties privées. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/staggertrain_h1_842.py <sortie>`. Réserve 2022–26 fermée, aucun ordre, aucun prix ou résultat individuel publié.
