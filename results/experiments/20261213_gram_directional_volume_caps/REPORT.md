# GRAM — un plafond par sens rend le signe plus souvent certain

[Protocole avant calcul](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json)

Sur **1 125 états synthétiques**, le flux brut restant certifie le signe dans **500 états** (44,44 %). Avec deux plafonds indépendants par sens, le calcul en certifie **700** (62,22 %), soit 200 de plus, dont 100 dans chaque sens. Les **2 268** réceptions testées après une certification conservent la conclusion quand les plafonds sont mis à jour. Le zéro reste ambigu, même s'il n'est qu'à une borne.

Pour flux reçu \(v\), budget brut restant \(T\), plafond achat \(B\) et vente \(S\), les extrêmes possibles sont \(v-\min(S,T)\) et \(v+\min(B,T)\) : les volumes de l'autre sens peuvent être nuls. Dès qu'on reçoit un paquet, on débite les trois budgets. Tout dépassement invalide le certificat ; les états restant possibles sont inclus dans ceux qui l'étaient avant réception.

Ce résultat **ne qualifie aucun plafond en temps réel sur Binance**. Le volume final d'une bougie ne peut pas fournir le plafond à une origine antérieure. La règle ne serait utilisable que si la source publiait à temps des contraintes contractuelles ou techniques réellement garanties ; un quantile historique n'est pas cette garantie. Aucun cours, score, ordre ou réserve. Deux exécutions exactes ; `node run.js`.