# VALID · Écarter les contrastes fragiles ne suffit pas à sauver le rang de volume

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Rejeu exact des prédictions Volume sur les fenêtres complètes du [pilote H+1](../20261215_h1_volume_rank_displacement/REPORT.md). Une seule ablation, pas de réentraînement : conserver ces prédictions sur les seuls signes stables après tout retrait de bougie, sinon repli CUT.

| Origines | Certificats | CUT | Volume d’origine | Volume si certifié |
|---|---:|---:|---:|---:|
| 2020, 8 760 | 4 106 | 56,819 % | 56,544 % | 56,910 % |
| 2021, 8 759 | 4 070 | 53,813 % | 53,201 % | 53,393 % |

En 2020, la garde écarte 94 dommages mais aussi 62 réparations ; le reliquat de 80/72 donne un gain brut de **0,091 point**, borne basse **−0,113**. En 2021, les changements conservés sont **51 réparations / 88 dommages**, et la BA reste sous CUT (borne basse −0,655 point, Brier pire). L’ablation améliore le candidat déjà faible, pas sa capacité établie à battre le repère.

Retirer une bougie dans la simulation peut inverser strictement le contraste volume sur 4 652 puis 4 686 fenêtres ; même la somme de corps réels change de signe sur 4 056 puis 3 936, contrairement au témoin à lettres bornées. Le certificat est un indicateur de robustesse structurelle, pas d’erreur future. Garde UTC et 256 fenêtres rejouées par énumération. La première sortie locale contenait deux JSON (sortie héritée en trop), supprimée pour obtenir un agrégat unique, sans toucher ni au fit ni à la règle. Aucun prix, cas publié ni réserve.
