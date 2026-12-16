# VALID · DVOL et volatilité réalisée du BTC ne racontent pas toujours la même chose

Audit du [gel partiel d’archive](../20261216_world_dvol_archive_reassembly/REPORT.md), sans charger les prévisions ou les réponses à prédire. Mesures observées sur fenêtres closes, ni résultat H+1 ni J+1.

| Corrélation des rangs sur mêmes origines | Toutes les heures, 3 265 cas | Minuit UTC seulement, 136 cas |
|---|---:|---:|
| Niveau DVOL vs volatilité réalisée du BTC | +0,644 | +0,668 |
| Variation en 24 h vs variation réalisée en 24 h | +0,379 | +0,474 |
| Variation DVOL avec un jour de retard supplémentaire | −0,018 | −0,054 |
| Même signe des variations observées, hors valeurs nulles | 64,33 % | 75,00 % |

Au niveau horaire, la corrélation des variations contemporaines vaut **+0,546** en juin (720 origines), contre **+0,041** en novembre (720). Le signe des variations coïncide pour **74,44 % et 52,65 %** respectivement, sans que cela soit une prévision. Il existe donc une différence descriptive qui justifie de ne pas substituer l’une des courbes à l’autre ; le niveau partage aussi beaucoup d’information avec la volatilité déjà réalisée. Les fenêtres horaires se chevauchent : elles ne constituent pas 3 265 observations indépendantes.

La bougie DVOL est prise une heure après sa clôture théorique, hypothèse prudente, et le témoin la vieillit d’un jour ; les fenêtres incomplètes ne sont pas imputées. **3 337** origines horaires sont admissibles au premier délai ; **3 265** le sont dans les deux bras comparés. La première heure de réception historique n’est pas observée. La prochaine étape est un test de transfert explicite avec volatilité réalisée comme témoin, pas une lecture directionnelle de ces corrélations. Réserve fermée.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json) · [Chargeur](../20261216_d1_token_cross_scale/frozen_loader.py), `PYTHONPATH=. python check.py frozen_loader.py panel_dvol.json` depuis la racine des entrées qualifiées.
