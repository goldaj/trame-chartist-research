# GRAM · Remise à zéro adaptative sous ordre partiel

[Protocole avant analyse](PROTOCOL.md) · [Code](check.mjs), `node check.mjs`. Quatre paquets de trois signes, 512 suites de comptes et de signe initial. La règle ferme après le nombre de bascules voulu, remet le compteur à zéro et choisit le seuil de deux ou trois selon le signe de fermeture. Les 2 048 préfixes obtenus concordent avec l'énumération sans fusion et le rejeu de préfixe isolé.

- Nombre de fermetures exact : **93/512** ; seuil en cours exact : **314/512** ; état entier exact : **58/512**.
- Sur **419/512**, le tri plus d’abord donne un nombre légitime pour un chemin mais incompatible avec au moins un autre chemin admissible. C'est un risque de reconstruction, pas un taux d’erreur probabiliste.
- Cas témoin : signe initial plus, comptes de plus `[0,0,0,2]`. Le seuil en cours reste 2 dans tous les cas, mais le nombre de fermetures est 1 ou 2. Un régime courant identifiable peut coexister avec une histoire de découpes ambiguë.

Ne figer que ce que l'ensemble des états certifie ; dans les autres cas conserver ensemble ou inconnu. À la fermeture du paquet, n'émettre ni l'heure interne de clôture ni une frontière inventée. Ce test n’est qu’une fixture, aucune mesure BTC et aucune réserve.