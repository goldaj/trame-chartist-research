# H+1 : le classement résiduel améliore légèrement le score, mais son plafond reste bas

[Protocole avant fit](PROTOCOL.md) · [Code](runner.py) · [Agrégats](metrics.json). 16 fichiers Bitstamp natifs 2018/2019, SHA vérifiés ; 8744 TRAIN, 6600 OOF Q2/Q3/Q4 2018, 2896 heures TEST sur deux blocs 2019. Même support et mêmes décisions LAST/NESTED/ROLL/LAG que [pile H1](../20261227_h1_nested_stack_support_transport/REPORT.md). Deux replays identiques, SHA256 `2f3ba488bb17cbfacac43da06f3b7aa0840283c97c4be90bdc7d40cda52d1e64`. Fixtures énumération, mi-rangs, invariance score et plafond passées. Pas de donnée Binance, pas de test réserve.

| Règle | BA | Delta LAST (pp) | Borne delta (pp) | Changements | Réparées / dégradées |
|---|---:|---:|---:|---:|---:|
| LAST | 55,896 | 0,000 | 0,000 | 0 | 0 / 0 |
| NESTED | 55,605 | -0,291 | -1,119 | 221 | 105 / 116 |
| ROLL | 55,346 | -0,550 | -1,311 | 175 | 79 / 96 |
| LAG | 55,706 | -0,190 | -0,459 | 23 | 9 / 14 |
| NESTED-RANK | 56,009 | 0,113 | -0,305 | 60 | 31 / 29 |
| ROLL-RANK | 55,955 | 0,059 | -0,137 | 14 | 8 / 6 |
| LAG-RANK | 55,896 | 0,000 | 0,000 | 0 | 0 / 0 |

Les trois coupures conditionnelles rank sont choisies uniquement sur les trois folds OOF, puis gelées. Aucun seuil oracle utilisé pour prendre les décisions.

| Score | AUC au sein du dernier signe non-hausse / hausse | AUROC global | Plafond seuil unique oracle | Plafond deux seuils oracle |
|---|---:|---:|---:|---:|
| NESTED | 51,960 / 54,230 | 57,321 | 56,131 | 56,131 |
| ROLL | 52,780 / 52,415 | 57,021 | 55,520 | 55,955 |
| LAG | 51,003 / 49,491 | 55,830 | 55,721 | 55,896 |

Scores en %. Les AUC intra-signe révèlent combien un classement conserve après séparation du signe déjà informatif. La coupure NESTED-RANK obtient +0,113 point par rapport à LAST, 31 réparations pour 29 dommages, borne −0,305 pp. ROLL-RANK +0,059, borne −0,137. LAG-RANK reproduit LAST. Il y a donc des corrections possibles dans les états, mais aucun gain établi. **Même la connaissance de toutes les réponses pour les deux seuils ne permet pas de dépasser 56,131 % avec NESTED**, +0,235 point sur LAST ; le plafond ROLL est 55,955 %, celui de LAG 55,896 %. À classement identique, la meilleure coupure après coup ne peut pas résoudre la distance de ~4 points vers 60. Les percentiles ne créent pas un classement intra-signe différent ; leurs plafonds et AUROC sont exactement réconciliés. Ce résultat exclut une famille de corrections, pas tous les routeurs ou toutes les sources d'information.

Ne pas optimiser d'autres seuils sur ce lot. Privilégier des grammaires capables d'augmenter le plafond de classement conditionnel et de corriger des erreurs distinctes. CUT historique non apparié, aucun modèle promu, aucun 60% confirmé. Aucun seuil, poids ni prévision par date publié.
