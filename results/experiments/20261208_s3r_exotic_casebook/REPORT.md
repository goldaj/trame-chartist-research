# H1-482 CASEBOOK — une table de 27 situations plutôt que Ridge
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/casebook_h1.py) · [Agrégats](metrics.json)

Les 27 situations sont observées. La table conjointe dispose d'au moins 100 exemples déjà connus dans sa catégorie pour 41 639 des 43 056 origines ajustables (96,71 %). Associer les trois informations dans un seul token change sensiblement plus de décisions que trois petites tables séparées, mais presque sans écart de score.

| Bras | Exactitude équilibrée | Brier | Décisions modifiées vs CUT |
|---|---:|---:|---:|
| Table conjointe | 55,628 % | 0,245702 | 1 298 |
| Trois tables marginales | 55,623 % | 0,245637 | 351 |
| Table conjointe, mèche décalée | 55,534 % | 0,245696 | 1 031 |
| CUT | 55,714 % | 0,245642 | 0 |

Écart conjoint–marges +0,0053 point, IC 95 % par mois [−0,161 ; +0,171] point. Ni interaction établie ni gain vs CUT sur 43 800 origines. Réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/casebook_h1.py exotic482/a`. Fixtures et hachage de la source vérifiés. Deux répétitions exactes ; SHA-256 agrégat `7cf8f0cd64c75ba208e6685845185becd5f957c2bf7dc938fa0a59a92ae8b2b8`, archive privée `c838ab8d419e94a0756fcd617991c86c8563c664e4dfe4f5ed95cb9814e46d8c`.
