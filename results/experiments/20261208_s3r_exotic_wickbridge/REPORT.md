# H1-485 WICKBRIDGE — les mèches bloquent les lignes de visibilité
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/wickbridge_h1.py) · [Agrégats](metrics.json)

Utiliser les mèches comme obstacles change au moins une arête dans 99,64 % des fenêtres ajustables. Les lignes visibles du dessus passent de 3,19 à 1,31 en moyenne ; celles du dessous, de 3,25 à 1,25. Ce changement de structure ne s'accompagne pas de gain de direction.

| Bras | Exactitude équilibrée | Brier | Décisions modifiées vs CUT |
|---|---:|---:|---:|
| Mèches comme obstacles | 55,461 % | 0,245645 | 840 |
| Clôtures comme obstacles | 55,487 % | 0,245648 | 843 |
| Ordre permuté | 55,476 % | 0,245645 | 992 |
| Marges seules | 55,480 % | 0,245647 | 825 |
| CUT | 55,714 % | 0,245642 | 0 |

Écart vs CUT −0,253 point, IC 95 % par mois [−0,371 ; −0,144] point. 43 800 origines, 43 056 ajustables. Ni sur les clôtures seules ni sur l'ordre permuté, le changement de géométrie n'a un avantage établi. Réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/wickbridge_h1.py exotic485/a`. Fixtures et hachage de la source vérifiés. Deux répétitions exactes ; SHA-256 agrégat `eeacea921f4f19babdd5e150217945b102ea7e2f8f72c3b4034564559d6588c0`, archive privée `4c059179a18adba2884762a4eb3b9430b3e959303cde7513141c81b52cf9f3ee`.
