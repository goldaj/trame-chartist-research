# H1-390 LIQUIDCLOCK — transfert du découpage par volume

[Protocole](../../../research/s3r_exotic/PROTOCOL_390_LIQUIDCLOCK.md) · [Code](../../../research/token_grammar/liquidclock_h1.py) · [Mesures](metrics.json) · [Volet D1](../20261207_s3r_d1_liquidclock/REPORT.md)

| Bras | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Frontières par volume cumulé | 55,678 % |
| Frontières fixes 4 × 42 h | 55,707 % |
| Volume décalé dans la fenêtre | 55,696 % |

43 800 origines, 644 décisions changées pour les vraies frontières. Face à CUT : −0,036 point (IC95 mensuel [−0,153 ; +0,082]). Brier 0,245562 contre 0,245642 ; l'écart descriptif ne constitue pas un gain directionnel. La coupe par volume ne devance aucun témoin. Résultat cohérent avec le manque de preuve à J+1, sans validation indépendante. Deux sorties CPU identiques, aucun réglage après résultat, réserve fermée.
