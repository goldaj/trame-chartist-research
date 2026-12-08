# H1-489 CANCELWALL — laisser deux blocs s’annuler, ou non
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/cancelwall_h1.py) · [Agrégats](metrics.json)

Autoriser les annulations entre deux blocs de huit heures réduit la masse absolue résiduelle moyenne de 34,89 % à 25,23 % de l'amplitude totale. Le net signé global reste identique. La masse résiduelle change dans 52,55 % des fenêtres ajustables ; sa moyenne ne change pas si l'on permute les bougies du traitement sans frontière, comme attendu pour une annulation totale.

| Bras | Exactitude équilibrée | Brier | Décisions modifiées vs CUT |
|---|---:|---:|---:|
| Annulations entre blocs | 55,467 % | 0,245625 | 1 050 |
| Annulations confinées à chaque bloc | 55,549 % | 0,245614 | 1 073 |
| Ordre permuté | 55,511 % | 0,245624 | 1 010 |
| Marges seules | 55,482 % | 0,245626 | 969 |
| CUT | 55,714 % | 0,245642 | 0 |

Écart vs CUT −0,248 point, IC 95 % par mois [−0,378 ; −0,113] point. Autoriser les annulations entre blocs ne bat pas le témoin qui les empêche. 43 800 origines, dont 43 056 ajustables. Les lots sont une représentation de bougies, pas des transactions. Réserve fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/cancelwall_h1.py exotic489/a`. Fixtures et hachage de la source vérifiés. Deux répétitions exactes ; SHA-256 agrégat `84544e25b90e752e4fc049b9bf7b25e3ea9bc7e80698878d362dd755bfc0b156`, archive privée `2d9ceacb20a9f53a9f97de1d8d8facb6f1f8e93765c4a1e4deb916398fe95c9d`.
