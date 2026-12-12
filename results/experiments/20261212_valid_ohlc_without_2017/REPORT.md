# VALID — Retirer 2017 réduit la perte OHLC à l'heure sans créer de gain robuste

[Protocole](PROTOCOL.md) 34ae9ee. Précontrôle UTC et préfixe réussis ; **2 146 heures appariées**, 16 blocs hebdomadaires. Même code, seuils et validation horaire que [H+1](../20261212_h1_ohlc_return_to_edge/REPORT.md), seule la composition TRAIN change. Novembre 2017 retire 718 heures par pli.

| Bras | Avec novembre 2017 | Sans novembre 2017 |
|---|---:|---:|
| CUT | 55,769 % | 55,769 % |
| Corps + masques | 54,966 % | 55,359 % |
| Positions O/C | 54,456 % | 55,509 % |
| Mots | 54,730 % | 55,355 % |
| Retard 60 min | 54,919 % | 54,990 % |

Retirer 2017 donne +0,625 point au mot [−0,060 ; +1,292], dans le même sens en 2019, 2020 et 2021. Mais le mot reste sous CUT et sous le témoin positions ; Brier du mot **se dégrade**, 0,247140→0,247500 (CUT : 0,247082). Le résultat suggère que plus long peut nuire ici, sans isoler changement de régime, durée et volume d'apprentissage. Le [masque varie fortement selon l'époque](../20261212_valid_ohlc_order_range_standardized/REPORT.md), mais ce n'est pas une preuve causale. Inclure à l'avenir un comparatif à nombre d'heures égal. Aucun candidat retenu. `PYTHONPATH=. python /chemin/check.py` depuis racine des archives, mono-CPU, réserve fermée.
