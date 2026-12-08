# H1-631 SUBCLAUSEFIT — la bougie parente exagère-t-elle son mot ?

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/subclausefit_h1.py)

La bougie agrégée 4 h et l'ordre des quatre clôtures H1 composent un seul mot. Deux scénarios de même rang final mais de mèches différentes produisent des liaisons distinctes ; modifier un autre bloc ou la suite ne change pas la lecture du premier bloc. Le témoin fait glisser seulement la correspondance des rangs aux blocs et garde tous les champs marginaux.

38 195 des 43 056 fenêtres ajustées (88,7 %) ont au moins une liaison différente face au témoin, mais la classification ne change que dans **197 cas**.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Liaison 4 h/H1 réelle | 55,593 % | 0,245505 |
| Liaison roulée d'un bloc | 55,628 % | 0,245504 |
| Marges seules | 55,618 % | 0,245499 |
| CUT | 55,714 % | 0,245642 |

Écart face à CUT −0,121 point, IC mensuel 95 % [−0,317 ; +0,067]. Pas d'avantage sur des rangs décalés ou les mêmes champs sans liaison. Le Brier nominal face à CUT est aussi dépassé par les marges. Deux replays exacts ; aucune réserve.
