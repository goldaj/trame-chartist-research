# VALID · Budget de décisions NESTEDCONTRAST

**Avec ses 14 décisions changées, même une version parfaite plafonnerait à 55,351 %.** À J+1, 1 826 jours de référence. Le calcul classe les réparations disponibles par poids dans l’exactitude équilibrée, avantageant systématiquement la classe la moins fréquente ; les deux budgets sont ceux rapportés par D1-763.

| Scénario | BA maximale |
|---|---:|
| TWIN | 54,521 % |
| Toute correction parfaite, 14 votes, dates librement choisies | 55,351 % |
| Toute correction parfaite, 144 votes, dates librement choisies | 63,061 % |

Il faut **au moins 93 corrections parfaites** pour 60 % : 6,64 fois le budget réellement utilisé, ou 64,58 % des 144 fermetures si chacune était une date éligible sans aucune dégradation. On **ne sait pas** combien des 144 dates sont des erreurs TWIN ni dans quelles classes ; 63,061 % surestime donc le potentiel réel. L’audit n’impose aucune borne générale au BTC, ni à un autre décodeur. La suite utile pour cette famille serait d’archiver le masque de fermeture privé et compter les erreurs accessibles par classe, pas ajuster de nouveau au seuil existant.

Deux répliques identiques ; fermeture de 2022–26, aucun fit. [Protocole](PROTOCOL.md) · [Correction bloquante](AMENDMENT.md) · [Code](replay.py) · [Agrégats](metrics.json). Rejouer avec `OPENBLAS_NUM_THREADS=1 python replay.py <archive_TWIN_D1-39.npz>`.
