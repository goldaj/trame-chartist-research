# H+1 · L'inversion d'âge change le token, aucune décision

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Préenregistrement `2fb0dafc47d434afb52dc887fa4345f986a19573`, 16 SHA, 1 297 fixtures et 364 préfixes, deux replays CPU identiques. 20 scores + 4 oracles diagnostiques.

| Bras | Août–sept. 2019 | Nov.–déc. 2019 | Réparées / dégradées (1) | (2) | Borne vs LAST (1 / 2 pp) |
|---|---:|---:|---:|---:|---:|
| LAST | 54,954 | 57,019 | 0/0 | 0/0 | 0,000 / 0,000 |
| COUNT | 55,268 | 57,022 | 4/0 | 1/1 | 0,078 / -0,149 |
| LAST-REL | 54,954 | 57,019 | 0/0 | 0/0 | 0,000 / 0,000 |
| LAST-INVERSION | 54,954 | 57,019 | 0/0 | 0/0 | 0,000 / 0,000 |
| LAST-RESET-REL | 54,954 | 57,019 | 0/0 | 0/0 | 0,000 / 0,000 |
| LAST-LOCAL-AGE | 54,954 | 57,019 | 0/0 | 0/0 | 0,000 / 0,000 |
| LAST-JOINT-AGE | 54,954 | 57,019 | 0/0 | 0/0 | 0,000 / 0,000 |
| LAST-REL-ROT | 54,954 | 57,019 | 0/0 | 0/0 | 0,000 / 0,000 |
| LAST-REL-LAG | 54,954 | 57,019 | 0/0 | 0/0 | 0,000 / 0,000 |
| LAST-INVERSION-ROT | 54,954 | 57,019 | 0/0 | 0/0 | 0,000 / 0,000 |

| Fenêtre | Origines | Inversion réelle / rotation | Codes inversion modifiés | Oracle masque réel / rotation |
|---|---:|---:|---:|---:|
| 2019AugSep | 1335 | 228 / 183 | 358 | 62,876 / 60,560 |
| 2019NovDec | 1335 | 197 / 183 | 345 | 63,574 / 62,701 |

Les huit variantes mémoire ont exactement zéro bascule par rapport à LAST, malgré inversion réelle à 228/197 origines sur 1 335 et rotation qui change 358/345 codes. Le contrôle mathématique de l'état est valide, mais le décodage de cette lettre ne modifie pas la direction dans ces deux fenêtres. L'oracle de correction parfaite sur la seule inversion réelle dépasse 60 %, 62,876 / 63,574 %, mais le témoin rotation dépasse également 60 % et n'est pas apparié en nombre de cas. Ne pas confondre une région où il existe des erreurs avec un signal pour les détecter. COUNT, témoin antérieur, 4R0D puis 1R1D ; pas de transport de ce petit gain. Comparaison non appariée au CUT gelé 55,308 % interdite comme preuve. Aucun nouvel ajustement de fenêtre ou de seuil, aucune promotion, réserve fermée.
