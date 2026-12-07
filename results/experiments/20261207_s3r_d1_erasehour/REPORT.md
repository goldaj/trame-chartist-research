# D1-311 ERASEHOUR — fragilité d’une journée à la suppression d’une heure

[Protocole](../../../research/s3r_d1/PROTOCOL_311_ERASEHOUR.md) · [Code](../../../research/token_grammar/erasehour_d1.py) · [Mesures](metrics.json)

| Bras | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Signature complète | 53,605 % |
| Signature triviale à deux champs | 53,554 % |
| Rotation des couples rendement/volume | 53,487 % |

1 826 origines, 95 décisions modifiées. Face à TWIN : −0,915 point (IC95 mensuel [−2,125 ; +0,240]). Face au témoin permuté : +0,119 point (IC95 [−0,149 ; +0,394]). Brier 0,247677 contre 0,247736. L'ordre des omissions n'apporte pas de gain établi. Les tests de collision, invariance, unité et lacune passent ; relectures CPU identiques, réserve fermée.
