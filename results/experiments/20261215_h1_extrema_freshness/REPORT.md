# BTC H+1 : utiliser le bloc clôturé à l'origine

Même support, même cible et même estimation que le premier pilote. La seule modification est le moment où le mot se clôt (origine o plutôt que o−1 h). Fixture : une barre postérieure à o ne change pas le mot ; retirer la barre clôturant à o le rend incomplet. Ce test suppose les données de clôture prêtes et ne mesure aucune latence de réception.

| Bras | 2020 BA | 2021 BA |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| OHLC | 56,637 % | 53,199 % |
| OHLC + dates | 56,612 % | 53,381 % |
| OHLC + demi-plages | 56,609 % | 53,135 % |
| OHLC + dates tournées | 56,753 % | 53,312 % |

Dates : 236 corrections / 255 dégâts puis 218 / 256, contre 116 / 112 puis 117 / 128 dans le pilote retardé. Le mot plus frais double presque les changements, sans améliorer leur sélection. Différence dates vs CUT, IC95 mensuel [−0,698 ; +0,304] puis [−0,819 ; +0,011] point. Réserve fermée, aucun signal promu.
