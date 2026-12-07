# D1-308 LIQUIDCLOCK — quatre fragments à volume comparable

[Protocole](../../../research/s3r_d1/PROTOCOL_308_LIQUIDCLOCK.md) · [Code](../../../research/token_grammar/liquidclock_d1.py) · [Mesures](metrics.json)

| Bras | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Frontières par volume cumulé | 53,902 % |
| Frontières fixes 4 × 42 h | 53,461 % |
| Volume décalé dans la fenêtre | 54,707 % |

1 826 origines, 79 décisions changées pour les vraies frontières. Écart de −0,619 point face à TWIN (IC95 mensuel [−1,520 ; +0,359]) et de −0,805 point face au témoin décalé (IC95 [−1,808 ; +0,170]). Brier 0,247676 contre 0,247736. Le placebo est le meilleur score brut, pas un nouveau repère ; la synchronisation du volume n'est pas étayée. Le découpage calcule des fragments sur des heures déjà closes, pas un signal intrasegment. Deux calculs CPU identiques, tests de collision, fragments vides, unité, lacune et futur. Réserve fermée.
