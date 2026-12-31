# H+1 — transfert du contraste de l'enveloppe sur trois bougies

**Non promu.** Le même codage qui n'apportait pas de gain J+1 est pratiquement inactif en H+1 : 10/12 scores nouveaux reproduisent exactement LAST, ACCEPT seul modifie les décisions mais perd en BA sur les deux fenêtres. Aucun résultat ni plafond double ≥60%, aucune borne strictement positive vs LAST ou COUNT8. Les seuils restent gelés.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](aggregates.json). Gel `05532aea2d1da11e8af3d31be4f6149bc76dbc44`. 16 SHA, TRAIN4215 heures, CAL4416 ; 1335+1335 origines DEV, strictement 2018/19, un fil CPU, aucune réserve. 8/8 scores de référence reproduits exactement, 12 nouveaux (6 vrais/6 nuls).

| Fenêtre | Code | BA % | Borne vs LAST pp | Borne vs COUNT pp | Borne vs rotation pp | R/D vs LAST | Support double | Plafond double % |
|---|---|---:|---:|---:|---:|---|---:|---:|
| 2019AugSep | LAST | 54,954 | — | — | — | — | — | — |
| 2019AugSep | COUNT8 | 55,268 | — | — | — | — | — | — |
| 2019AugSep | SIGNED | 54,954 | 0,000 | -0,632 | — | 0/0 | 1335/1335 | 54,954 |
| 2019AugSep | ABS | 54,954 | 0,000 | -0,632 | — | 0/0 | 1335/1335 | 54,978 |
| 2019AugSep | ENV3-PRESSURE | 54,954 | 0,000 | -0,632 | 0,000 | 0/0 | 1335/1335 | 54,954 |
| 2019AugSep | ENV3-PRESSURE-ROT | 54,954 | 0,000 | -0,632 | 0,000 | 0/0 | 1335/1335 | 55,444 |
| 2019AugSep | ENV3-ACCEPT | 54,433 | -1,033 | -1,503 | -1,033 | 7/13 | 1335/1335 | 55,392 |
| 2019AugSep | ENV3-ACCEPT-ROT | 54,954 | 0,000 | -0,632 | 0,019 | 0/0 | 1335/1335 | 55,131 |
| 2019AugSep | ENV3-REJECT | 54,954 | 0,000 | -0,632 | 0,000 | 0/0 | 1335/1335 | 55,738 |
| 2019AugSep | ENV3-REJECT-ROT | 54,954 | 0,000 | -0,632 | 0,000 | 0/0 | 1335/1335 | 55,406 |
| 2019NovDec | LAST | 57,019 | — | — | — | — | — | — |
| 2019NovDec | COUNT8 | 57,022 | — | — | — | — | — | — |
| 2019NovDec | SIGNED | 57,019 | 0,000 | -0,157 | — | 0/0 | 1335/1335 | 57,019 |
| 2019NovDec | ABS | 57,019 | 0,000 | -0,157 | — | 0/0 | 1335/1335 | 57,019 |
| 2019NovDec | ENV3-PRESSURE | 57,019 | 0,000 | -0,157 | 0,000 | 0/0 | 1335/1335 | 57,645 |
| 2019NovDec | ENV3-PRESSURE-ROT | 57,019 | 0,000 | -0,157 | 0,000 | 0/0 | 1335/1335 | 57,115 |
| 2019NovDec | ENV3-ACCEPT | 56,991 | -0,598 | -0,642 | -0,598 | 11/11 | 1335/1335 | 57,182 |
| 2019NovDec | ENV3-ACCEPT-ROT | 57,019 | 0,000 | -0,157 | -0,519 | 0/0 | 1335/1335 | 57,532 |
| 2019NovDec | ENV3-REJECT | 57,019 | 0,000 | -0,157 | 0,000 | 0/0 | 1335/1335 | 57,019 |
| 2019NovDec | ENV3-REJECT-ROT | 57,019 | 0,000 | -0,157 | 0,000 | 0/0 | 1335/1335 | 57,019 |

ACCEPT 54,433→56,991 contre LAST54,954→57,019. Sept réparations de classe0 et treize détériorations de classe1 dans le premier lot ; onze et onze dans le second, 20/22 décisions modifiées. Borne -1,033/-0,598 pp vs LAST et -1,503/-.642 COUNT. Les codes diffèrent de SIGNED 1047/1058 origines, mais le support double 1335/1335 exclut ici une simple pénurie de données. Le maximum rétrospectif avec double support est 57,645 %. L'enveloppe des trois heures n'améliore pas la séparation des corrections. Rotation préserve les triplets légaux, pas toute autocorrélation. 525 géométries, 6561 fixtures, distinctions4046/3774/2906, 364 préfixes ; deux reprises identiques1,375/1,354 s, SHA-256 `8342eafdd04857c29fe3b68b1a3849e44ca6229a708201fb133a42c0e7a66f14`. Parité exacte 8/8. Aucune conclusion financière. Ne pas retuner.
