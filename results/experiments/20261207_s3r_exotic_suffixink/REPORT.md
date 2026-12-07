# H1-385 SUFFIXINK — phrases inédites et suffixe ouvert

[Protocole](../../../research/s3r_exotic/PROTOCOL_385_SUFFIXINK.md) · [Code](../../../research/token_grammar/suffixink_h1.py) · [Mesures](metrics.json)

| Bras | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Parseur LZ78, ordre réel | 55,703 % |
| Mot trié | 55,708 % |
| Mot permuté | 55,703 % |

Sur 43 800 origines, le parseur change seulement 19 décisions ; écart face à CUT de −0,012 point (IC95 mensuel [−0,032 ; +0,007]). Brier 0,245641 contre 0,245642 ; pas de gain établi. Les fixtures séparent des histogrammes égaux et vérifient le suffixe censuré, les lacunes, l'unité et l'édition future. Deux calculs CPU identiques ; aucun réglage après résultat ni accès à la réserve.
