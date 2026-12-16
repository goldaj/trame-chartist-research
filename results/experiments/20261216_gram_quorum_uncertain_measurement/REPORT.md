# GRAM — Un quorum peut rester indécidable même après réception
Deux sources distinctes confirment un signe. L’événement est daté dans un intervalle, et le rapprochement exige un écart d'au plus deux ticks. On ne déclare le quorum que si **toutes** les positions admissibles satisfont la fenêtre ; on l’écarte si aucune ne la satisfait. Sinon, le token garde l’état « inconnu ».

Sur **1 296 paires** d’intervalles, les bornes géométriques retrouvent exactement l'énumération des **4 900** heures appariées : **306 certains, 660 impossibles, 330 indécidables (25,46 %)**. La règle des milieux certifierait à tort comme certains **138** des 330 cas ambigus ; prendre systématiquement les dates les plus récentes en certifierait **174**. Avec deux intervalles de largeur maximale, l’ambiguïté atteint 68/121. Aucun des 3 888 contrôles de disponibilité n’émet de token avant la seconde réception.

C’est un contrôle structurel, pas un score de marché. À réutiliser lorsque les dates sont attestées mais pas les heures de diffusion. Séparer « on a reçu les deux données » de « on sait que leurs observations sont proches ».

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Résultats](results.json).
