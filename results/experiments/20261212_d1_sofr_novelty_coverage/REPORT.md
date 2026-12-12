# J+1 : la dispersion élargit la couverture du repo, sans modèle validé
92 jours T4 2021 ; 58 changements d'édition ont une clôture cible exploitable, en retirant l'édition d'initialisation et en respectant la [garde SIFMA/NY Fed](../20261212_world_sofr_calendar_gate/REPORT.md). La présence d'une nouvelle édition ne signifie pas que les chiffres changent.

| Variation activant le candidat idéal | Jours actifs | Erreurs TWIN corrigeables (non-hausse / hausse) | Plafond rétrospectif |
|---|---:|---:|---:|
| Médiane | 6 | 1/0 | 58,676 % |
| Queue supérieure − médiane | 11 | 2/1 | 60,851 % |
| Queue bouge sans la médiane | 5 | 1/1 | 59,740 % |
| Écart interquartile | 22 | 8/1 | 67,518 % |
| Au moins un des trois | 28 | 9/2 | 69,693 % |

TWIN sur ce lot : 57,565 %. **Les plafonds ne sont pas des backtests de prédicteurs** : ils supposent pouvoir connaître et corriger toutes les erreurs TWIN parmi les jours actifs, sans en créer aucune. La queue seule ne corrigerait que deux dates supplémentaires même dans cet idéal si la médiane est inchangée. L'écart interquartile offre plus de support, mais surtout pour les non-hausses : nouvelle hypothèse à éprouver sur plusieurs années de séances qualifiées, avec témoin calendrier/âge et garde après révision. Ne sélectionner ni décembre ni les nouveautés positives a posteriori. Aucun modèle additionnel ajusté, aucune réserve ouverte.

Rejeu `OPENBLAS_NUM_THREADS=1 python /chemin/check.py SOFR.json`, même helper TWIN et métriques que [l'essai J+1](../20261212_d1_temporal_coefficient_agreement/REPORT.md), scripts WORLD [calendrier](../20261212_world_sofr_calendar_gate/check.py) et [source](../20261212_world_sofr_tail_clock/check.py) renommés `calendar_input.py` et `sofr_input.py`.
