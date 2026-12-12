# J+1 : le sélecteur prudent n’autorise aucune correction

[Protocole avant score](PROTOCOL.md) · [Code](check.py). Rejeu des [piles USD](../20261212_d1_stack_gold_clock/REPORT.md), du [solde VIX](../20261212_d1_vix_open_episode/REPORT.md) et du [vote de franchissements M1](../20261212_d1_intraday_barrier_vote/REPORT.md). 173 journées d'ajustement du sélecteur jusqu'à juin 2021, 183 de suivi juillet–décembre. Les modèles et prédictions des trois bras n'ont pas été modifiés. Les réponses du suivi ne changent aucune cellule apprenante quand elles sont retournées.

| Politique | Précision équilibrée | Corrigées / ajoutées |
|---|---:|---:|
| TWIN | 54,809 % | 0 / 0 |
| N'importe quel désaccord | 50,179 % | 44 / 52 |
| Au moins deux voix | 56,788 % | 8 / 4 |
| Sélecteur causal, 4 cellules | 54,809 % | 0 / 0 |
| Oracle a posteriori | 78,720 % | 44 / 0 |

Les deux cellules à une voix avaient 15/43 et 17/39 corrections dans l’ajustement. Les deux à plusieurs voix comptaient 8 et 3 cas seulement, sous le seuil de 20. Aucune n'est autorisée. Le vote à deux tire un petit gain brut d'à peine douze décisions modifiées ; ce n’est ni une confirmation ni une raison de baisser rétroactivement les seuils. L'oracle connaît les réponses et ne constitue pas un résultat prédictif. Réserve fermée ; pas d'ordres ni résultats par cas.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_d1_three_signal_router/check.py PILOTE_PILES GRAM_PILES PAXG803 PILOTE_VIX GRAM_VIX PRÉFIXE_CBOE PILOTE_BARRIÈRES_J1 PILOTE_BARRIÈRES_H1 GRAM_BARRIÈRES`.