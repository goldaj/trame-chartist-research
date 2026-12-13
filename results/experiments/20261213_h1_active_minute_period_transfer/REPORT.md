# H+1 — le marché récent est autrement plus dense

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Strates OOF anciennes](../20261213_h1_early_active_minute_strata/REPORT.md)

**69 191 origines alignées auprès des sources minute et horaire**, sans trou dans l'heure passée. Les deux CUT sont natifs de leurs périodes et utilisent leurs seuils respectifs.

| Minutes effectivement négociées (sur 60) | Avant 2017 : heures / BA CUT | 2017–21 : heures / BA CUT |
|---|---:|---:|
| 0–10 | 56 / 65,625 % | 9 / 58,333 % |
| 11–30 | 4 088 / 59,963 % | 148 / 48,466 % |
| 31–50 | 13 956 / 57,788 % | 2 708 / 54,967 % |
| 51–60 | 7 291 / 55,710 % | 40 935 / 55,789 % |

Les heures à 51–60 minutes négociées passent de **28,71 %** du lot ancien à **93,46 %** du lot 2017–21. Dans cette seule strate très représentée récemment, le score ancien et le score plus récent sont quasiment égaux. Appliquer les **mêmes poids de densité par classe**, sur l'équivalent de 10 147 cas par période et en excluant les strates sans support suffisant, ramène l'écart de **1,87 point** (repères bruts **57,580 % et 55,714 %**) à **0,87 point** (**56,325 % et 55,460 %**).

Une partie de l'écart brut est donc compatible avec un changement d'activité ; ce n'est pas une attribution causale, puisque les deux entraînements et d'autres variables diffèrent. Ne pas prendre le bon score des heures très calmes avant 2017 comme un raccourci vers 60 % dans un régime nettement plus actif. Les quelques observations modernes de ces heures calmes ne valident pas un transfert. Aucun réglage, deux replays exacts, aucune réserve.