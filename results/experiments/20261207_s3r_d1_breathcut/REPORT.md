# D1-303 BREATHCUT — frontière à rupture d'amplitude

[Protocole](../../../research/s3r_d1/PROTOCOL_303_BREATHCUT.md) · [Code](../../../research/token_grammar/breathcut_d1.py) · [Mesures](metrics.json)

| Bras | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Coupe adaptative | 54,368 % |
| Coupe à mi-journée | 54,419 % |
| Coupe miroir | 53,749 % |

1 826 origines communes, 147 décisions changées pour la coupe adaptative. Face à TWIN : −0,153 point (IC95 mensuel [−1,175 ; +0,848]). Brier 0,247849 contre 0,247736. La coupe ne fait pas mieux que celle à mi-journée ; son avantage descriptif sur le miroir n'est pas établi non plus. Le token n'est calculé qu'à la clôture du jour et ne peut pas être utilisé pour annoncer rétroactivement la frontière. Fixtures de collision, causalité et unité ; sorties privées et agrégats identiques après deux relectures CPU. Réserve fermée.
