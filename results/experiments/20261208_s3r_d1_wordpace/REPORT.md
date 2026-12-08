# D1-396 WORDPACE — deux mots choisissent la durée du suivant
[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/wordpace_d1.py) · [Agrégats](metrics.json)

Après deux mots de même signe non nul, la grammaire passe à quatre heures pour le mot suivant ; sinon elle lit deux heures. 28,07 % des mots clos durent quatre heures. Le nombre de mots change dans 63,36 % des fenêtres par rapport au calendrier de la veille. Un fragment non clos est préservé comme tel.

| Bras | Exactitude équilibrée | Brier | Décisions modifiées vs TWIN |
|---|---:|---:|---:|
| Longueur réévaluée par les signes | 52,402 % | 0,248017 | 212 |
| Coupures de la veille | 53,233 % | 0,247870 | 244 |
| Coupures fixes de deux heures | 52,207 % | 0,247950 | 234 |
| Marges seules | 52,707 % | 0,247774 | 188 |
| TWIN | 54,521 % | 0,247736 | 0 |

1 826 jours, dont 1 706 ajustables. Écart vs TWIN −2,119 points, IC 95 % par mois [−3,742 ; −0,406] points. L'écart vs les coupures fixes traverse zéro ; les coupes de la veille obtiennent un meilleur score nominal. Aucun gain établi, réserve 2022–26 fermée.

Rejouer en Python 3.12.16, CPU à un fil : `PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/wordpace_d1.py daily396/a`. Fixtures et hachage de la source vérifiés. Deux répétitions exactes ; SHA-256 agrégat `82f1a965d4215eda59b7dc0e3c20286f562eb279fb591240817766648f79c25a`, archive privée `19c560f5054f47443470d02623f90dcdfb14d9b515b9293c6425a7bab40949d8`.
