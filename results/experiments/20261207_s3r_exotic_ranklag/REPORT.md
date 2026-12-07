# H1-395 RANKLAG — concordance ordinale prix–volume avec un pas d'écart

[Protocole](../../../research/s3r_exotic/PROTOCOL_395_RANKLAG.md) · [Code](../../../research/token_grammar/ranklag_h1.py) · [Mesures](metrics.json)

| Bras | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Retards croisés ±1 h | 55,518 % |
| Couplage contemporain | 55,700 % |
| Volume décalé dans la fenêtre | 55,586 % |

43 800 origines, 391 décisions modifiées. Face à CUT : −0,196 point (IC95 mensuel [−0,285 ; −0,117]) ; face au couplage contemporain : −0,181 point [−0,312 ; −0,063]. Brier 0,245670 contre 0,245642. La relation décalée, telle que codée ici, dégrade le résultat sur ce panel rétrospectif ; ne pas extrapoler à d'autres décalages et ne pas les régler sur ces résultats.

Tests d'ordre, ex æquo, lacune, unité et invariance au futur ; deux relectures CPU identiques, aucun nouvel appel ni ouverture de réserve.
