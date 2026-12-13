# VALID · Préserver l’ordre des reçus ne revient pas à décaler toute la série

Sur la fixture de **243 suites**, on obtient **64** signes certifiés avec délais indépendants quelconques, **72** si les réceptions restent ordonnées, et **104** avec un seul retard commun. Le calcul dynamique ordonné concorde avec les **11 655** affectations exhaustives admises (contre **16 807** sans contrainte). Les ensembles de possibilités sont emboîtés, mais **40 signes certifiés sous retard commun** ne le sont pas avec la seule borne indépendante.

Avec `−1,+1,−1,−1,−1`, la plage en seizièmes [−50,+3] devient [−48,−1] si l’ordre de réception est préservé. En revanche `+1,0,−1,−1,−1` reste ambigu même sous ordre préservé ; seul le retard uniformément appliqué le certifie. Et sous retard commun, `+1,0,0,−1,−1` produit −23 puis −14 puis +4 selon le délai 0,1,2 : le facteur multiplicatif conserve le signe uniquement quand la décision n'exclut aucun événement.

Le protocole natif ne doit revendiquer ni ordre ni retard commun sans preuve. Ce contrôle n’utilise aucun reçu réel et ne modifie pas le futur pilote ±1 BTC. [Protocole](PROTOCOL.md) · [Code](fixture.cjs) · [Mesures](metrics.json).
