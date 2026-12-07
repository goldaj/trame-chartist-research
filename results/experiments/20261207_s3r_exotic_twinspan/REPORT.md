# H1-445 · TWINSPAN : les fourchettes inter-places ne battent pas les marges simples

Après correction de la base par les huit heures antérieures, les fourchettes de Binance et Bitstamp se chevauchent sur 79,82 % de leur union en moyenne dans le lot ajusté. La dernière fourchette a une intersection nulle sur 333 des 36 268 origines ajustées. Les mèches ne sont donc pas redondantes avec les clôtures, mais le test ne montre pas de gain directionnel.

| Bras sur 43 800 origines, CUT hors couverture | Direction équilibrée H+1 | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Fourchettes, base causale | 55,646 % | 0,245674 |
| Forme autour de l’ouverture propre | 55,569 % | 0,245660 |
| Fourchettes retardées d’une semaine | 55,608 % | 0,245641 |
| Marges simples | 55,651 % | 0,245637 |

L’écart à CUT est −0,069 point (IC apparié mensuel [−0,176 ; +0,042]) et celui face aux marges est −0,005 point. Corriger la base avant de comparer fait nominalement mieux que repartir de chaque ouverture (+0,077 point, IC [−0,015 ; +0,183]), mais pas assez pour établir un effet. Deux monnaies de cotation et des marchés liés ne constituent pas une validation indépendante, pas de conclusion de rentabilité.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/twinspan_h1.py), [agrégats](metrics.json). Deux répliques identiques ; collision, garde et échelle testées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/twinspan_h1.py exotic445/a`. Archives et repères épinglés par empreinte, aucune sortie individuelle publiée, réserve fermée.
