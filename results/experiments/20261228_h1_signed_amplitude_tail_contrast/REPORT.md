# Contraste signé des queues d'amplitude — H+1

**Verdict : tous les bras produisent exactement LAST.** 16 évaluations, 4096 fixtures, 16 SHA natifs validés, 8742 TRAIN. [Protocole](PROTOCOL.md) gelé dans `529d3c048a8803ec1d64c5892d5ad1095528b2a8`, [code](run.py), [agrégats](metrics.json).

| DEV | N | BA % tous bras | JOINT vs ROT / REVERSE / LAG tokens distincts | changements décisions |
|---|---:|---:|---|---:|
| 2019AugSep | 1446 | 54.976 | 974 / 992 / 295 | 0 |
| 2019NovDec | 1446 | 56.922 | 992 / 968 / 299 | 0 |

Les contrastes d'amplitude, BAG et témoins modifient les symboles mais jamais le franchissement du seuil de décision sur 2892 origines. Les pertes probabilistes peuvent diverger : voir balanced_nll. Ne pas confondre alias de décisions sur ces cohortes et identité pour toute entrée possible/après refit. Contrairement à J+1, on ne trouve même pas de corrections ou dégradations ; cela confirme l'intérêt d'un dédoublonnage par signature avant de multiplier les bras. Pas de preuve indépendante, CUT non apparié, réserve fermée, aucune promotion.
