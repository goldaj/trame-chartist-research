# D1-398 CASEBACK — repli progressif pour les tokens rares
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/caseback_d1.py) · [Agrégats](metrics.json)

Sur 1 706 jours ajustables, 18 des 27 états théoriques apparaissent. La table conjointe avait au moins 25 exemples de la même catégorie pour 81,42 % des jours ; seulement quatre n'en avaient aucun. Le poids moyen de la table conjointe dans le repli progressif est de 67,35 %.

| Bras | Exactitude équilibrée | Brier | Décisions modifiées vs TWIN |
|---|---:|---:|---:|
| Table conjointe avec repli progressif | 51,978 % | 0,248393 | 309 |
| Table conjointe avec seuil strict | 52,453 % | 0,248666 | 309 |
| Trois tables marginales | 54,622 % | 0,247899 | 77 |
| TWIN | 54,521 % | 0,247736 | 0 |

Écart repli progressif–TWIN −2,542 points, IC 95 % par mois [−4,387 ; −0,694] points. L'écart vs seuil strict traverse zéro. Les tables séparées dépassent TWIN de 0,102 point brut, mais se dégradent en Brier ; ce test n'établit pas de nouvelle référence. Réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/caseback_d1.py daily398/a`. Fixtures et hachage de la source vérifiés. Deux répétitions exactes ; SHA-256 agrégat `faa22b7a7ed93675c59413e6395cbf9a3189603c205763bbb16fce8368a983a6`, archive privée `5e674ef1c9b445c88a6f5ba171d76ef4ebfad277e28356f97bdcfd4d894eeff8`.
