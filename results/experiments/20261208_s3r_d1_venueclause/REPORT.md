# D1-399 VENUECLAUSE — mots de désaccord entre places
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/venueclause_d1.py) · [Agrégats](metrics.json)

Les deux clôtures tombent dans des moitiés de fourchette opposées pour 9,27 % des paires synchrones, contre 54,51 % en décalant Binance d'une heure. Le mot reste ouvert dans 128 des 1 442 fenêtres ajustables. Les 1 826 jours sont comptés, avec couverture commune de 1 575 jours et repli TWIN hors ajustement.

| Bras | Exactitude équilibrée | Brier | Décisions modifiées vs TWIN |
|---|---:|---:|---:|
| Mots synchrones | 53,630 % | 0,247843 | 82 |
| Mots avec Binance retardé | 54,385 % | 0,247784 | 77 |
| Rangs des places séparés | 54,088 % | 0,247815 | 44 |
| TWIN | 54,521 % | 0,247736 | 0 |

Écart vs TWIN −0,890 point, IC 95 % par mois [−1,620 ; −0,179] point. L'écart vs le témoin retardé est aussi négatif dans cet intervalle. L'alignement crée une grammaire différente, pas un gain de direction démontré. Réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/venueclause_d1.py daily399/a`. Fixtures et hachages de l'archive vérifiés. Deux répétitions exactes ; SHA-256 agrégat `cc55b0b4fdd1b97637f2a77bca3f2250d3359dd802e6010f8cc814dcce93b42c`, archive privée `5bbcffc225d46689d748faf634e5c3c891abb5836f94d5c76ad9b7aa5dbdee81`.
