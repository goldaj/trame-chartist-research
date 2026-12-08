# H1-473 NESTSPAN — une pile de bougies imbriquées
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/nestspan_h1.py) · [Agrégats](metrics.json)

Sur 43 800 origines, dont 43 056 ajustables, la profondeur terminale diffère du témoin fondé sur la largeur seule dans 79,28 % des fenêtres ajustables. On observe 2,94 inclusions et 1,45 inclusions inverses par fenêtre, contre 1,34 et 1,84 dans l'ordre permuté. C'est une différence de structure, pas une preuve de prévision.

| Bras | Exactitude équilibrée | Brier | Décisions changées vs CUT |
|---|---:|---:|---:|
| Pile d'inclusions | 55,513 % | 0,245651 | 883 |
| Pile de largeurs | 55,446 % | 0,245654 | 873 |
| Ordre permuté | 55,534 % | 0,245650 | 870 |
| Résumés simples | 55,484 % | 0,245647 | 825 |
| CUT | 55,714 % | 0,245642 | 0 |

Écart vs CUT −0,201 point, IC 95 % par mois [−0,326 ; −0,082] point. L'écart vs largeur (+0,067 point) ne se distingue pas de zéro, et l'ordre permuté fait légèrement mieux. Aucun gain établi; réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/nestspan_h1.py exotic473/a`. Fixtures et hachage de la source vérifiés. Deux répétitions identiques octet pour octet (`c2a537ada2185e4337199beefff50e7e38836b54daf5f30a09e9e65f049063f6` pour l'agrégat; `36530fd907bb2191b8793cb295dc903766802175b7acc3f460345389236f9029` pour l'archive privée). Aucune prévision individuelle publiée.
