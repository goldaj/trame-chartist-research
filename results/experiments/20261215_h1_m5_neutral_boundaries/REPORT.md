# H+1 · La zone neutre modifie les coupes, pas les prévisions de façon fiable

| Variante | 2020 (8 760 heures) | 2021 (8 759 heures) |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Retours seuls | 56,716 % | 53,997 % |
| Signe brut | 56,841 % | 53,847 % |
| Conservation du signe fort | 56,826 % | 53,810 % |
| Neutralité instantanée | 56,703 % | 53,895 % |
| Conservation, témoin à coupes identiques | 56,785 % | 53,869 % |
| Neutralité, témoin à coupes identiques | 56,942 % | 53,916 % |

Sur 36 pas, la conservation ramène les coupes de 12,20 à 10,10 (2020) et de 12,10 à 10,77 (2021). La neutralité instantanée les porte à 13,91 et 13,69. Le sens de l'effet structurel synthétique se retrouve sur le marché, sans gain robuste de direction : tous les intervalles des écarts vs CUT couvrent zéro, et le témoin de neutralité devance l'encodage non déplacé les deux années. Ce n'est pas une comparaison entre bras à nombre global de coupes égal ; c'est un appariement exact de chaque bras avec son propre témoin.

[Protocole](PROTOCOL.md) fixé au commit `2e1dda72a0b9b12ae5d306975b3fb4e47ced43f7`, [mesures](metrics.json), [code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP CUT_NPZ ../20261215_h1_binance_trade_size/check.py` ; le troisième argument est le lecteur H1 « taille des transactions », identifié exactement par SHA-256 dans le code. Modèle ajusté sur 8 755 origines TRAIN. Tests synthétiques causaux et fenêtre incomplète passés. Aucun 60 % confirmé, aucune ouverture de la réserve.