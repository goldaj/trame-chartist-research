# H1-401 VIEWDRIFT — l'attention Wikipédia retardée ne dépasse pas CUT

[Protocole](../../../research/s3r_exotic/PROTOCOL_401_VIEWDRIFT.md) · [Code](../../../research/token_grammar/viewdrift_h1.py) · [Mesures](metrics.json)

| Bras | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| FR et EN + interaction | 55,698 % |
| EN seul | 55,688 % |
| FR seul | 55,684 % |
| Interaction retardée d'une semaine de plus | 55,685 % |

Sur 43 800 origines, 43 056 ajustées mais seulement **1 796 jours de source distincts**. Le modèle change 148 décisions. Face à CUT : −0,017 point (IC95 mensuel [−0,078 ; +0,044]) ; face au témoin ancien, +0,013 point [−0,053 ; +0,079]. Brier 0,245641 contre 0,245642 ; aucun gain établi. Les ratios sont calculés sur les agrégats rétrospectifs et la disponibilité de sept jours pleins est une hypothèse explicite, pas une preuve de valeurs d'époque. Pas de signal d'annonce ni de causalité de langue.

Horloge UTC et édition future testées, caches qualifiés, deux calculs CPU identiques. Réserve fermée ; ne pas rechoisir le délai en fonction de ce score.
