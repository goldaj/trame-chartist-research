# H+1 — la marge brute ne choisit pas les bons désaccords

[Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats par année/classe](metrics.json)

25 391 origines OOF communes avant 2017. Le meilleur des trois routages figés reste sous CUT, sans une seule année positive et avec plus de dégradations que de corrections dans **chacune** des classes.

| Bras | Précision équilibrée | Corrections / dégradations vs CUT |
|---|---:|---:|
| CUT local ancien | 57,580 % | 0 / 0 |
| RANGS natif | 55,574 % | 2 307 / 2 817 |
| RANGS si CUT à ≤ 1 point de son seuil | 57,302 % | 586 / 656 |
| RANGS si sa marge atteint ≥ 2 points | 56,727 % | 1 098 / 1 315 |
| Les deux conditions | 57,358 % | 331 / 387 |

Le faible éloignement du seuil de CUT n'est pas à lui seul un signal de correction, et une marge élevée de RANGS ne compense pas. Pas de recherche de nouveau seuil sur ces mêmes cas. Ce n'est pas le benchmark 2017–21 ; aucun résultat ne remplace CUT (55,714 % sur la campagne historique de 43 800 origines). Deux replays exacts, CPU un fil ; aucun ajustement ni réserve.