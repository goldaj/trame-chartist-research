# VALID — le léger gain de Brier vient des décisions inchangées

Sur **1 826 jours**, le [consensus de trois horaires](../20261212_d1_clock_shift_consensus/REPORT.md) perd **0,932 point** de précision équilibrée mais baisse nominalement le Brier de **0,0000897**. IC95 mensuel de cette baisse **[−0,000204 ; +0,000404]**, donc pas de gain de probabilité statistiquement établi. Le recalcul reprend exactement les mêmes prévisions.

| Cellule vs TWIN | Jours | Contribution à la baisse du Brier (×10⁻⁴) |
|---|---:|---:|
| Même direction juste | 915 | +3,080 |
| Même direction fausse | 777 | −1,025 |
| Direction réparée | 59 | +2,816 |
| Nouvelle erreur | 75 | −3,974 |

Les décisions inchangées apportent **+2,055 ×10⁻⁴** de baisse de Brier ; les changements en reprennent **1,158 ×10⁻⁴**. Les **244** jours dont la probabilité TWIN se trouve à moins de 0,005 du seuil concentrent **78,2 %** de la dégradation nette de direction. L'amélioration du Brier vient d'ailleurs que de cette zone : la tranche à ≥0,02 du seuil apporte +1,249×10⁻⁴ à la baisse de perte. Ce n'est pas une règle d'activation validée et ne justifie pas de calibrer ces seuils après lecture. La dissociation est cohérente avec l'hypothèse du plateau : apprendre à corriger les choix à la frontière reste une tâche distincte.

Protocole avant analyse `07dd31d`, code `b83168f`. Garde UTC, somme des contributions réconciliée, doubles relectures CPU identiques. [Agrégats](metrics.json) · [Programme](check.py). Aucun cas publié, réserve fermée.