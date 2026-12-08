# H1-480 CHANNELWEAVE — les deux derniers caractères choisissent le suivant
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/channelweave_h1.py) · [Agrégats](metrics.json)

Le parseur prend le signe de la mèche quand les deux derniers caractères déjà émis sont identiques et non nuls. Il choisit ce canal sur 43,29 % des positions. Par rapport à une règle fondée sur les deux corps bruts, au moins un caractère change dans 92,05 % des fenêtres ajustables et le dernier dans 21,26 %.

| Bras | Exactitude équilibrée | Brier | Décisions modifiées vs CUT |
|---|---:|---:|---:|
| Commutation selon la grammaire émise | 55,509 % | 0,245647 | 962 |
| Commutation selon les corps bruts | 55,486 % | 0,245659 | 980 |
| Alternance fixe | 55,598 % | 0,245583 | 1 054 |
| Marges seules | 55,534 % | 0,245654 | 875 |
| CUT | 55,714 % | 0,245642 | 0 |

43 800 origines, dont 43 056 ajustables. Écart vs CUT −0,206 point, IC 95 % par mois [−0,307 ; −0,102] point. Aucun avantage établi de la commutation par les caractères déjà émis, malgré des séquences différentes. Réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/channelweave_h1.py exotic480/a`. Fixtures et hachage de la source vérifiés. Deux répétitions exactes ; SHA-256 agrégat `8dc233d53b08241bf25191bcfd8ac1f66d56fbd16c818c8312fa4cda85752bac`, archive privée `a160ef70ea2636e8bde1c0451ce604b184fbcb476799111a146c36153fda6690`.
