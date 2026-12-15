# GRAM — Distinguer une divergence d’amplitude d’un effet de seuil

Les deux places ont exactement les mêmes marges latentes dans le scénario nul. Le compteur binaire diffère pourtant dans **36 920 cas sur 91 125 (40,51 %)** sous l’erreur simulée ; la règle par intervalle ne certifie **aucune fausse divergence**. Elle ne certifie l’égalité que dans **6 859** cas, et laisse tous les autres indéterminés.

Quand un vrai décalage synthétique de deux unités existe entre places, il fait diverger les deux comptes latents dans **71 442** cas par scénario. Le certificat retrouve **18 460** vraies différences (~25,84 %), sans en inventer. Exemple : un compteur observé à 1 contre 0 n’est pas une preuve de divergence si les plages compatibles sont [0,1] et [0,0]. Calibrer une marge réelle de mesure ou d’horloge avant d’appliquer la règle ; ±1 est seulement le scénario de cet essai. Les comptes d’amplitude ne sont pas des sens de marché.

Pas de score BTC, ni revendication de bruit de cet ordre chez Binance/Bitstamp. Symétrie et bornes contrôlées par énumération. Rejeu : `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
