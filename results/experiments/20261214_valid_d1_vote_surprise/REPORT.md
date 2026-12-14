# Un motif de votes inhabituel n’indique pas quand changer d’expert à J+1

TRAIN : 153 désaccords du premier semestre 2021 dont la cible est close avant le second. Test : **178** origines du second semestre, **165** désaccords admissibles et mêmes dates pour tous les candidats. Une distance plus grande aux votes récents quantifie un changement de contexte, pas un écart futur de marché.

| Routeur | Précision équilibrée | AUROC des désaccords | Réparations / dégradations |
|---|---:|---:|---:|
| TWIN | 55,738 % | — | — |
| Verdict, marge, nombre de votes | 53,918 % | 0,512 | 6 / 9 |
| + distance moyenne (30 jours) | 54,462 % | 0,513 | 7 / 9 |
| + moyenne et minimum | 53,299 % | 0,506 | 7 / 11 |
| + mêmes distances, retard 7 jours | 54,424 % | 0,501 | 8 / 10 |

La distance moyenne fait aussi bien que la médiane de son placebo apparié, **54,462 %** (quantiles 5–95 % : 51,087–57,836 %), mais ne bat pas TWIN. La distance minimale ne rétablit pas le signal. Aucun seuil ajusté après résultat, cette fenêtre courte n’établit pas l’absence de tout effet. Aucun gain confirmé.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). Rejeu : mêmes arguments que [la ventilation du menu J+1](../20261214_valid_d1_oracle_half_class/REPORT.md). Aucune valeur source ou prévision par date publiée, aucune réserve ouverte.