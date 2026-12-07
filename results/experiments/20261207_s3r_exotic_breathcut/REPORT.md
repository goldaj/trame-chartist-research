# H1-384 BREATHCUT — transfert à l'heure suivante

[Protocole](../../../research/s3r_exotic/PROTOCOL_384_BREATHCUT.md) · [Code](../../../research/token_grammar/breathcut_h1.py) · [Mesures](metrics.json) · [J+1](../20261207_s3r_d1_breathcut/REPORT.md)

| Bras | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Coupe adaptative | 55,670 % |
| Coupe médiane fixe | 55,711 % |
| Coupe miroir | 55,643 % |

Sur 43 800 origines, 907 décisions changées pour la coupe adaptative. Face à CUT : −0,044 point (IC95 mensuel [−0,184 ; +0,096]). Brier 0,245592 contre 0,245642 ; le témoin fixe descend à 0,245563. La coupe adaptative ne devance ni le témoin fixe ni CUT ; résultat qualitatif cohérent avec J+1, sans constituer un échantillon indépendant. Fixtures communes, deux replays CPU exacts, réserve fermée.
