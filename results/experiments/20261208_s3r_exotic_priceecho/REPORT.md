# H1-481 PRICEECHO — relire la courbe au prix courant
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/priceecho_h1.py) · [Agrégats](metrics.json)

Sur les 43 056 fenêtres ajustables, 30,79 % des fourchettes antérieures contiennent le prix de clôture à l'origine, contre 14,40 % avec les corps seuls. Au moins une touche change dans 81,47 % des fenêtres. La médiane des quatre dernières clôtures touche 40,14 % des fourchettes. Ces lectures n'utilisent que les bougies déjà closes.

| Bras | Exactitude équilibrée | Brier | Décisions modifiées vs CUT |
|---|---:|---:|---:|
| Requête au prix courant, fourchettes | 55,498 % | 0,245652 | 875 |
| Requête au prix courant, corps | 55,464 % | 0,245644 | 961 |
| Requête à la médiane, fourchettes | 55,509 % | 0,245628 | 868 |
| Marges seules | 55,480 % | 0,245646 | 825 |
| CUT | 55,714 % | 0,245642 | 0 |

Écart vs CUT −0,216 point sur 43 800 origines, IC 95 % par mois [−0,343 ; −0,097] point. Ni le prix courant ni le recours aux mèches ne donnent de gain directionnel établi. Réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/priceecho_h1.py exotic481/a`. Fixtures et hachage de la source vérifiés. Deux répétitions exactes ; SHA-256 agrégat `b2bf5d421bd79810ca5a971fae712e809161a26e4b40d2e59e3f3d5b7445a4d4`, archive privée `aa6ae5b6a659e10c6fa764b6d401e993df938ef13295318b9e2200aceecc0f50`.
