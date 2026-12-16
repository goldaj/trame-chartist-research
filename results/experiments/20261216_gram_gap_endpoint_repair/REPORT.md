# GRAM · Le retour d’un flux ne révèle pas son mouvement pendant le trou

| Certitude parmi 625 chemins synthétiques | Deux points finaux seuls | Avec un milieu observé (flux A) |
|---|---:|---:|
| Signe du dernier pas de A | 150 (24,0 %) | 625 (100 %) |
| Signe du dernier pas de B | 150 (24,0 %) | 150 (24,0 %) |
| Derniers signes de A et B opposés ou non, certain | 90 (14,4 %) | 305 (48,8 %) |
| Inversion de signe dans A, certaine ou exclue | 300 (48,0 %) | 625 (100 %) |

Une hausse cumulée de deux pas ne prouve pas une hausse pendant chacun. Dans cette fixture à sauts bornés, le dernier signe est certain si la variation totale excède deux unités en valeur absolue. La formule d’intervalle a été confrontée à toutes les complétions. Imputer la moitié de la variation à chaque pas, ou tout au dernier, donne le mauvais signe du dernier pas sur **250/625** chemins par flux. Les deux imputations ratent **200/625** inversions par flux, car elles ne permettent aucun renversement. Imputer l’absence de mouvement rate **500/625** derniers signes.

Pour [les mesures océaniques USDA](../20261216_world_usda_grain_holiday_2021/REPORT.md), garder la variation **sur deux semaines**, sa durée et le masque de la semaine sautée. Sans borne de variation attestée sur les vrais flux, on ne certifie pas même le seuil construit ici. L’information du retour n’était pas disponible pendant le trou. Aucun score prédictif.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Comptes](results.json).
