# Barrières mobiles : les anciens records peuvent rater une vraie sortie

**589 824 scénarios synthétiques**, trois paquets non ordonnés chacun. Quand les deux barrières restent fixes ou s'écartent, l'enveloppe des prix bruts reproduit le scan complet sur 262 144 scénarios. Si un franchissement est le premier et que sa barrière s'éloigne, un ancien prix plus extrême l'aurait déjà franchie : le point doit donc être un record du côté concerné.

Lorsque l'une des barrières se rapproche, ce raisonnement ne tient plus. Un prix répété peut franchir un seuil devenu plus proche **sans nouveau record de prix**. Sur 327 680 scénarios avec resserrement, l'enveloppe brute se trompe **20 452 fois (6,24 %)**, dont 13 756 sorties complètement perdues et 3 864 cas où la frontière est au bon paquet mais la cause incomplète. Les autres erreurs déplacent le premier paquet.

**Correctif sans regard vers le futur :** enregistrer le maximum du paquet moins le déplacement de la barrière haute, et le minimum moins le déplacement de la barrière basse. Dans ces deux coordonnées séparées, chaque seuil redevient constant. Les records des valeurs corrigées suffisent exactement ; les deux côtés du même paquet peuvent être présents sans inventer d'ordre. Sur le test complet, zéro divergence avec le scan brut et les contrôles de préfixe passent. En contrepartie, le test avec resserrement garde 85,13 % des paquets, contre 64,45 % pour le raccourci erroné. Ces pourcentages viennent d’un alphabet discret sur seulement trois paquets, pas d'un marché réel.

Le déplacement doit être connu quand le paquet ferme. Cela s'applique à une trajectoire fixée au départ ou calculée causalement avant chaque décision ; cela ne permet pas de choisir arbitrairement une pente **après** compression en supposant qu'une enveloppe pour une pente suffit pour toutes. Prochain usage possible : un token avec resserrement déterminé au début par un état observé, comparé à la même cadence sans resserrement. Aucun score BTC, aucun prix, aucune réserve.

[Protocole avant calcul](./PROTOCOL.md), [script](./check.py), [agrégats](./metrics.json). Rejeu : `python check.py`.
