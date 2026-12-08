# D1-394 CREDITSTATE — premier test du régime de crédit Fed
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/creditstate_d1.py) · [Agrégats](metrics.json)

Les 19 publications des audits ont fourni 1 563 jours admissibles sur 1 826. Après les critères historiques d'apprentissage, **923 jours, représentant seulement 11 éditions différentes**, ont pu recevoir une correction. Le poids d'entraînement est réparti à égalité entre éditions et les comparaisons sont rééchantillonnées par épisode temporel, pas par jour.

| Bras | Exactitude équilibrée | Brier | Décisions changées vs TWIN |
|---|---:|---:|---:|
| Niveau et écart de l'édition connue | 54,580 % | 0,247664 | 47 |
| Niveau et écart de l'édition précédente | 54,555 % | 0,247689 | 55 |
| Ancienneté seule | 54,181 % | 0,247796 | 23 |
| TWIN | 54,521 % | 0,247736 | 0 |

Écart vs TWIN +0,059 point, IC 95 % indicatif [−0,694 ; +0,942] point ; écart vs édition précédente +0,025 point, [−0,513 ; +0,570] point. Trop peu de publications et peu de différence face à la version retardée : aucun gain établi et aucune nouvelle référence. Réserve 2022–26 fermée.

Sources : audits des dates et effectifs dans [D1-392](../20261208_s3r_d1_sloos2017/REPORT.md), [H1-477](../20261208_s3r_exotic_sloosclock17/REPORT.md) et les éditions ultérieures liées dans l'index. Le fichier d'agrégats liste les dix fichiers d'entrée et leurs hachages. Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/creditstate_d1.py daily394/a`. Fixtures et deux répétitions exactes ; SHA-256 agrégat `810e40871c4f6318ccb6ec537acbd2e67353363ed43e739b8b1a2d7adb23fdc0`, archive privée `628d61387fda37177aa12dc618edf234d65de118969f724dae5ffbfd5f434e82`. Aucune prévision individuelle publiée.
