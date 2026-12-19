# Élargir les échanges aide, mais ne suffit pas à mélanger tous les chemins

[Protocole](PROTOCOL.md) · [Code](replay.js). Deux exécutions identiques de `node replay.js`. Les échanges adjacents reproduisent exactement le témoin précédent. Sur les **949 groupes à plusieurs chemins** :

| Portée d’une transposition | Groupes déconnectés | Chemins dans ces groupes | Groupes de rythme global variable avec un îlot de rythme constant |
| --- | ---: | ---: | ---: |
| Adjacent | 175 | 2 742 | 75 |
| Jusqu’à deux positions | 115 | 1 710 | 56 |
| Toute paire dans le bloc | 115 | 1 710 | 56 |

Aucun groupe n’a été davantage fragmenté en élargissant la portée. L’invariance OHLC et des amplitudes peut empêcher de relier certains chemins par une succession de transpositions, même sans limite de portée. Les nombres sont propres à ce lot synthétique ; l’égalité des totaux ne démontre pas des temps de mélange égaux. Un témoin global doit employer une autre construction ou annoncer ses limites. Aucun score prédictif, aucun marché ni accès à la réserve.
