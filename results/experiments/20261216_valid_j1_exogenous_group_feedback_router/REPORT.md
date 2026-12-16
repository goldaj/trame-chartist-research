# VALID — Apprendre quels filtres externes écouter ne stabilise pas J+1

| Direction équilibrée BTC | 2020, 366 j | 2021, 365 j |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Fusion fixe 2/4 | 57,791 % | 55,109 % |
| Retour après chaque clôture, par filtre | 57,383 % | 55,403 % |
| Même retour retardé de sept jours | 56,909 % | 55,403 % |
| Retour sans les signaux, même support | 58,522 % | 55,122 % |

Le retour immédiat change 14 puis 3 décisions. Il répare 8 puis 1 erreurs, en ajoute 6 puis 2. Il ne bat pas le sélecteur sans indicateurs en 2020 ni TWIN en 2021. Une mémoire suffisante n'est disponible que sur 27/21 désaccords pour les filtres, contre 61/35 pour le témoin sans signal. En 2021, les trois bascules immédiates comme retardées contiennent une réparation, et les Brier ne s’améliorent pas. Cette édition du retour après clôture, avec informations exogènes, complète les expériences précédentes mais ne généralise pas une hausse de direction.

Même source, cohortes et modèles que [la fusion fixe](../20261216_valid_j1_four_exogenous_gate_fusion/REPORT.md). Horloge UTC et mutation qui inverse les réponses futures vérifiées dans chaque variante. Le vote utilise des réponses déjà closes et disponibles à l’origine et aucun nombre de jours ou seuil n’a été adapté. Rejeu `PYTHONPATH=. python check.py pression.py racine_trame parent.py loader.py`. Aucune réserve.
