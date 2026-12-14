# Les deux petits gains ne résistent pas au contrôle mensuel

| Bras gelé vs référence | Gain (points) | IC95 % par semaines | IC95 % par mois |
|---|---:|---:|---:|
| Funding H+1, 2021 | +0,040 | [−0,083 ; +0,167] | [−0,107 ; +0,178] |
| COT retardé J+1, lot 1 826 jours | +0,602 | [−0,120 ; +1,324] | [−0,168 ; +1,375] |

Le funding ne change de décision que dans **23 des 53 semaines** ; 12 comportent plus de corrections que de torts, 9 inversement. Le COT retardé donne une borne unilatérale 95 % très proche de zéro au découpage semaine (**+0,008 point**) et négative au découpage mois (**−0,038 point**). L'effet J+1 ne change pas de signe si on retire un mois, mais cette stabilité n’efface ni l'incertitude d'échantillonnage ni la sélection après coup. Ni l'un ni l'autre n'est promu.

Reproduction stricte des bras [funding](../20261214_valid_funding_relative_selector/REPORT.md) et [COT](../20261214_d1_cot_gross_vs_rotation/REPORT.md), deux tailles de blocs sans filtrage des décisions, 4 096 tirages chacun et scores contrôlés avant agrégation. Rejouer chaque script depuis le corpus source avec un fil CPU et les modules d'audit COT épinglés. Pas de réserve, pas de sortie par cas ni de nouvelle validation indépendante.
