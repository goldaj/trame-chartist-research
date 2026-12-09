# H1-923 · MACRORESTORE-H1
Même token marché BTC/ETH + M2 + CPI, mêmes **6 164 heures évaluées** ; seules les deux [éditions originales de M2](../20261209_s3r_exotic_m2gapcheck/REPORT.md) sont rétablies en TRAIN. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/macrorestore_h1_923.py) · [Agrégats](metrics.json).

| Variante | Avant | Avec éditions retrouvées |
|---|---:|---:|
| CUT à heures communes | 53,651 % | 53,651 % |
| Deux marchés sans macro | 53,554 % | 53,602 % |
| M2 seule ajoutée | 53,879 % | 53,911 % |
| M2 et CPI en additif | 53,862 % | 53,684 % |
| M2 et CPI, interactions | 53,439 % | 53,555 % |
| Édition passée, mêmes horloges | 53,781 % | 53,765 % |

En additif, le nouveau panel est à +0,033 point contre CUT (IC [−0,566 ; +0,671]) ; en interactions, −0,096 point (IC [−0,546 ; +0,379]). La différence ancienne/nouvelle n’est établie dans aucun des deux cas, ni sur les 4 200 heures TRAIN communes, ni après ajout des heures. La variante M2 seule n’est qu’un témoin descriptif ; sa perte logarithmique reste supérieure à CUT. Aucun gain directionnel robuste à H+1. Ce résultat n’est pas à mélanger au +1,480 point nominal du [test J+1](../20261209_s3r_d1_macrorestore/REPORT.md).

TRAIN passe de 4 200 à 5 542 heures, sept à neuf mois M2, huit éditions CPI inchangées, onze à quinze couples. Le replay du panel ancien reproduit les agrégats H1-916 à l’identique. Deux replays CPU finaux identiques ; ni données de place, ni prédictions par origine, ni réserve ouvertes à la publication. Aucun nouvel identifiant de grammaire.
