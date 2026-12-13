# SHOCKLEASE : à nombre de fermetures égal, l’avance reste incertaine

Relire le préfixe de 16 heures de chocs avec les règles gelées de [SHOCKLEASE](../20261207_s3r_d1_shocklease/REPORT.md). **942 origines sur 1 826** disposent d'une rotation non identique qui préserve les instants des chocs et les quatre effectifs (ouvertures, fermetures, expirations et attentes restantes). 1 726 rotations admissibles, et **839 origines effectivement ajustées** avec le minimum d'entraînement ; retour exact à TWIN ailleurs. Même support pour les trois bras.

| Bras | Précision équilibrée totale | Sur les 839 ajustées | Brier | Réparées / ajoutées |
|---|---:|---:|---:|---:|
| TWIN | 54,521 % | 54,226 % | .247736 | — |
| Ordre réel, marge fixe | 54,766 % | 54,728 % | .247708 | 58 / 54 |
| Rotation appariée, marge fixe | 54,487 % | 54,193 % | .247639 | 62 / 62 |
| Marges seules | 53,724 % | 52,465 % | .247743 | 26 / 41 |

Ordre réel moins TWIN **+0,246 point**, IC mensuel apparié [−0,880 ; +1,407]. Ordre réel moins contrôle apparié **+0,279 point**, IC [−0,589 ; +1,136]. Le Brier favorise le témoin. Le contraste de direction ne démontre pas d'avantage ; ni le changement de masque ni ces intervalles ne constituent une réplication indépendante de SHOCKLEASE, qui ajustait plus de jours avec son ancien témoin. Les rotations égalisent les quatre totaux mais la moyenne peut lisser les durées, les âges et les déséquilibres signés : ne pas attribuer automatiquement le faible contraste à la seule syntaxe. Pas de promotion ni recherche d’un masque différent après ce résultat.

[Protocole avant analyse](./PROTOCOL.md), [script](./check.py), [résultats et SHA](./metrics.json). Contrôle de minuit, absence de rotation, rotation non identique admissible et repli exact vérifiés. `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python results/experiments/20261213_d1_shocklease_matched_rotation/check.py` depuis la racine avec inputs et TWIN épinglés. Aucune réserve ni données individuelles publiées.
