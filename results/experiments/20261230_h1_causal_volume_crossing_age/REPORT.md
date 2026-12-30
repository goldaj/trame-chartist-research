# Âge des franchissements causaux prix-volume H+1

**Non promu.** Préenregistrement a530008eb654564177aaf72450d78332b8d13ca8. Parent 36/36 BA reproduites ; 12 nouveaux scores, 48 évaluations/rejeux. 16 SHA, 6 561 fixtures dont 2 324/3 508/3 508 différences de code sous rotation, 364 préfixes ; deux exécutions identiques 8,752/8,626 s, SHA-256 `d47e526de626e9ac53892b8384e6202c4b8a72a5954f4268bc84df8f1741c991`. Huit états horaires haut/bas par rapport aux seize observations précédentes, âge 8 si aucune transition.

| Fenêtre | Bras | BA % | Plafond double appui % | Double appui | Codes différents de SIGNED |
|---|---|---:|---:|---:|---:|
| 2019AugSep | HIST-AGE | 54,954 | 54,954 | 1335/1335 | 999 |
| 2019AugSep | HIST-AGE-ROT | 54,954 | 55,037 | 1335/1335 | 1022 |
| 2019AugSep | HIST-ENTER | 54,954 | 55,679 | 1335/1335 | 999 |
| 2019AugSep | HIST-ENTER-ROT | 54,954 | 55,694 | 1335/1335 | 1037 |
| 2019AugSep | HIST-EXIT | 54,954 | 55,412 | 1335/1335 | 1040 |
| 2019AugSep | HIST-EXIT-ROT | 54,954 | 54,954 | 1335/1335 | 1069 |
| 2019NovDec | HIST-AGE | 57,019 | 57,083 | 1335/1335 | 997 |
| 2019NovDec | HIST-AGE-ROT | 57,019 | 57,510 | 1335/1335 | 1038 |
| 2019NovDec | HIST-ENTER | 57,019 | 57,019 | 1335/1335 | 986 |
| 2019NovDec | HIST-ENTER-ROT | 57,019 | 57,019 | 1335/1335 | 1041 |
| 2019NovDec | HIST-EXIT | 57,019 | 57,075 | 1335/1335 | 990 |
| 2019NovDec | HIST-EXIT-ROT | 57,019 | 57,161 | 1335/1335 | 1082 |

**12/12 scores reproduisent exactement LAST**, 54,954 puis 57,019 %, en dépit de 986 à 1082 codes différents de SIGNED sur 1335 origines. Appui double complet pour les 12, zéro réparation et dégradation ; borne LAST zéro, COUNT8 −0,632 puis −0,157 point, rotation appariée zéro. Le maximum de plafond double appui vaut 55,694 % en août–septembre (ENTER-ROT), 57,510 % en novembre–décembre (AGE-ROT), non causal. Aucun score ni plafond à 60 %, aucun gain. Le résultat montre un alias de décision malgré la richesse des représentations, et non une absence de variations. Ne pas retuner. Témoins locaux, pas de vecteurs CUT disponibles pour ces origines. Aucune réserve ni prix, poids, prévision par cas ou modification de bot.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](results.json).
