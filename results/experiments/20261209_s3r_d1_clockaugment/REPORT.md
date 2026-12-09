# D1-717 CLOCKAUGMENT · La stabilité d'horloge s'achète, pas la précision

Contraindre le décodeur à lire cinq horloges anciennes réduit de **70,0 %** l'écart de correction entre la clôture et huit heures plus tôt (par rapport à la moyenne sans contrainte). La prévision à la bonne heure donne **54,325 %**, au-dessus du décodeur à horloge unique (**53,156 %**), mais sous **TWIN 54,521 %**. Les IC appariés recouvrent zéro face aux deux : stabiliser ce que le modèle lit ne démontre pas qu'il lit le bon signal.

| Apprentissage, lecture à la clôture | J+1 | Brier | Écart moyen des ajustements 0 vs 8 h, points |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Horloge unique | 53,156 % | 0,247708 | 1,771 |
| Moyenne des cinq vues | 53,927 % | 0,247760 | 1,954 |
| Cinq copies de poids total un | 53,885 % | 0,247713 | 1,087 |
| Cohérence renforcée, poids 4 | 54,325 % | 0,247719 | 0,585 |

La variante renforcée change 56 directions face au mélange des copies, gain nominal +0,441 point, IC95 % par mois **−0,402 à +1,307**. Contre TWIN, 50 corrections et 55 dégradations ; −0,195 point, IC95 % −1,276 à +0,894. Le score Brier ne s'améliore pas par rapport au témoin à horloge unique.

Les fenêtres de 24 h se terminent 0, 1, 2, 4 ou 8 heures avant l'origine, sans bougie future et sans modifier la cible. La perte avec un poids de cohérence 1 est celle des cinq vues avec une seule unité de poids : erreur numérique ≤2,64×10⁻¹⁶ dans la vérification explicite. Pas cinq observations indépendantes. Les 1 826 dates BTC 2017–21 sont conservées dont 1 706 ajustées ; même embargo de 20 jours, seuil fixe, tests unitaires de préfixe et échelle vérifiés. Réserve 2022–26 fermée. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat par jour publié.

[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/clockaugment_d1_717.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/clockaugment_d1_717.py daily717/a`.
