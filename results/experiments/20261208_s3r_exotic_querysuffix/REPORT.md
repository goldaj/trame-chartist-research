# H1-626 QUERYSUFFIX — retrouver un contexte et lire son successeur

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/querysuffix_h1.py)

La dernière paire interroge six configurations antérieures et les poids déterministes lisent ce qui a suivi chacune. La réponse ne mobilise aucune observation nouvelle ni entraînement neuronal. Le témoin conserve les mêmes poids mais décale les successeurs, la moyenne uniforme reproduit une information déjà dans les marges (avec une autre régularisation). La fixture découple poids et valeurs et vérifie l'absence de fuite.

Les poids se concentrent sur **4,10 clés effectives sur six** en médiane (inverse de la somme des poids au carré). Les trois champs diffèrent du témoin dans les 43 056 fenêtres ajustées, mais seulement **121 décisions** sur 43 800.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Successeurs associés aux clés | 55,660 % | 0,245630 |
| Successeurs décalés | 55,681 % | 0,245633 |
| Uniforme redondant | 55,671 % | 0,245628 |
| Marges seules | 55,656 % | 0,245632 |
| CUT | 55,714 % | 0,245642 |

Écart vs CUT −0,055 point, IC mensuel 95 % [−0,130 ; +0,028]. L'association temporelle ne bat pas le témoin. Brier nominal, pas de gain de direction. Deux replays exacts ; aucune réserve.
