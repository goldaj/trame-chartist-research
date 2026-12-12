# J+1 — Scinder les heures d'un intervalle Arca aide face à son total mais pas face à TWIN

[Protocole](PROTOCOL.md) 04fbbde. Précontrôle UTC, coupure future, horaire raccourci et exclusion des heures manquantes vérifiés. 69 jours / 48 fermetures TRAIN. Sur 365 jours 2021, intersection **347 jours / 238 fermetures**, les autres jours restent TWIN. Parmi les 238 fermetures, 47 couvrent plus de 24 h et 4 donnent un signe opposé entre rendement total et heures récentes. Comptage par origine : 49/347 intervalles longs, 4 contradictions.

| Même intersection 2021 | BA | Brier |
|---|---:|---:|
| TWIN | 55,424 % | 0,249946 |
| Âge + durée + jour | 54,288 % | 0,250139 |
| Récent seul | 54,288 % | 0,250104 |
| Total non scindé | 54,865 % | 0,250220 |
| Ancien et récent séparés | 55,199 % | 0,249332 |
| Scission retardée 7 j | 54,306 % | 0,249607 |

Scission : 31 corrections, 32 nouvelles erreurs ; +0,33 pt face au rendement total, intervalle mensuel 95 % **[−1,32 ; +2,03]**, et −0,22 pt face à TWIN **[−4,03 ; +2,91]**. Avec fallback sur 365 jours : 55,471 % contre 55,698 %. Le Brier ponctuel s'améliore, sans démonstration de robustesse ni classement directionnel supérieur. Aucun candidat retenu.

Exécuter `PYTHONPATH=. python /chemin/check.py` depuis la racine des archives, mono-CPU. PAXG/USDT au calendrier Arca, pas performance de GLD ni USD, ni cours bruts. Réserve fermée.
