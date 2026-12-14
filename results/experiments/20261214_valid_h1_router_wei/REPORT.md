# Le WEI à âge égal améliore un peu le classement, pas le choix de changer de prévision H+1

Même population de désaccords admissibles : **341 heures / 36 éditions TRAIN**, **407 heures / 44 éditions MONITOR**. Hors de ces désaccords, CUT reste toujours la prévision. Scores sur toutes les 8 759 origines horaires 2021.

| Routeur | AUROC des erreurs sur désaccords | Précision équilibrée | Réparations / dégradations |
|---|---:|---:|---:|
| CUT seul | — | 53,813 % | — |
| Contexte commun | 0,521 | 53,824 % | 5 / 4 |
| + âge de l’édition | 0,520 | 53,824 % | 5 / 4 |
| + pente à âge égal | **0,538** | 53,792 % | 10 / 12 |
| + pente mixte | 0,521 | 53,802 % | 5 / 6 |

La pente à âge égal ne fait pas mieux que le placebo à même budget : médiane 53,838 %, contre 53,792 % réel, et quantiles 5–95 % [53,769 ; 53,929]. L’AUROC plus haute est descriptive, incertitude sur 44 éditions indépendante d’un bootstrap par heure, et rien ne justifie de modifier le seuil en regardant le MONITOR. Aucune promotion.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). Rejeu : mêmes arguments que [le routeur ADS](../20261214_valid_h1_router_ads_context/REPORT.md), en remplaçant son dernier argument par le [panneau événement WEI](../20261214_world_wei_event_contract/REPORT.md). Les sceaux de quatre branches et du panel sont vérifiés par le script. Aucune réserve ni valeur source publiée.