# GRAM — Le spread relatif et la direction ne transportent pas la même information sous conversion

**2 025 paires-échelles**. Les 675 conversions avec facteur fixe préservent toutes les lettres. Dans les 1 350 conversions avec facteur variable, 612 signes du bid, 684 signes de l’ask, 612 signes du milieu et 304 signes de largeur absolue changent. **Aucun** signe de variation de spread relatif ne change, par calcul exact. Le signe du milieu bascule strictement de hausse à baisse ou inversement 388 fois. Fréquences de fixture, non extrapolables à des marchés.

Exemple : [1,2] → [2,3] fait monter les deux côtés. Multiplier la première cote par 3 et la seconde par 1 donne [3,6] → [2,3], et les deux baissent. En revanche `2*(ask−bid)/(ask+bid)` est invariant à chaque date car un même facteur positif s’annule au numérateur et dénominateur ; son sens de variation survit aussi.

Conséquence pour un token monde : garder **séparément** les signes natifs de prix, le bloc de prix relatif (BTC/or, ou paire convertie sous une vraie observation FX) et un bloc de géométrie comparable tel que le spread relatif. Ne pas coller directement USD à USDT ; ne convertir que lorsque la parité est effectivement observable dans le même découpage causal. Un spread invariant en unités n’établit pas comparabilité d’instruments, de liquidité ou d’horloges.

Reproduire : `node check.js`, [protocole](PROTOCOL.md). Aucun score BTC.
