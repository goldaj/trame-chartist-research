# Direction cumulée depuis le début de la journée H+1

Protocole gelé `830dad2869ab36b736b948f197f6e70a58fad990`, 16 SHA, 24 contrôles d'alignement, 8 710 TRAIN et 1 414 + 1 414 DEV. Support commun 49h. Toutes les cellules TRAIN observées, aucune case inconnue dans DEV. 16 évaluations, réserve fermée.

| Lot | Bras | BA | NLL | Réparations / dégradations vs LAST |
|---|---|---:|---:|---:|
| 2019AugSep | LAST | 54,985 % | 0.68874 | 0/0 |
| 2019AugSep | TODAY | 54,985 % | 0.68927 | 0/0 |
| 2019AugSep | YESTERDAY_SAME | 54,985 % | 0.68872 | 0/0 |
| 2019AugSep | ROLL24 | 54,985 % | 0.68885 | 0/0 |
| 2019AugSep | AGE | 54,985 % | 0.68865 | 0/0 |
| 2019AugSep | TODAY_AGE | 54,985 % | 0.69045 | 0/0 |
| 2019AugSep | YESTERDAY_AGE | 54,985 % | 0.68877 | 0/0 |
| 2019AugSep | OPENTODAY | 54,985 % | 0.68917 | 0/0 |
| 2019NovDec | LAST | 57,087 % | 0.68322 | 0/0 |
| 2019NovDec | TODAY | 57,087 % | 0.68284 | 0/0 |
| 2019NovDec | YESTERDAY_SAME | 57,087 % | 0.68277 | 0/0 |
| 2019NovDec | ROLL24 | 57,087 % | 0.68305 | 0/0 |
| 2019NovDec | AGE | 57,087 % | 0.68399 | 0/0 |
| 2019NovDec | TODAY_AGE | 57,087 % | 0.68268 | 0/0 |
| 2019NovDec | YESTERDAY_AGE | 57,087 % | 0.68341 | 0/0 |
| 2019NovDec | OPENTODAY | 57,087 % | 0.68285 | 0/0 |

**Aucun changement directionnel dans les sept enrichissements** : 54,985 % puis 57,087 %. TODAY et YESTERDAY_SAME diffèrent sur 634/739 origines, TODAY et ROLL24 sur 358/371. Malgré la variation des états, les orientations apprises restent les mêmes. TODAY_AGE récent améliore descriptivement NLL 0,68268 vs0,68322 mais dégrade la fenêtre antérieure (0,69045 vs0,68874), pas de gain de décision. La cohorte perd 24 cas aux débuts des segments par rapport aux études 25h, les scores LAST ne sont pas directement comparables sans appariement. CUT gelé 55,308 % descriptif seulement ; vecteurs exacts non appariés. Aucun 60 % confirmé, ne pas retuner phases.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Aucun prix, prévisions individuelles ou poids publié.
