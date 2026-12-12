# Le nombre d’ordres peut sauver un signe, pas reconstruire le carnet

[Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](METRICS.json). La [notice technique BitMEX](https://testnet.bitmex.com/blog/the-technical-details-of-our-lot-size-change-on-xbtusd-swap-and-xbt-futures) distingue annulation ou arrondi **par ordre**. Si un seul niveau contient n tailles entières positives totalisant S, le nombre de nouveaux lots possibles est compris entre :

- minimum : `max(0, ceil((S − n(L−1))/L))` ;
- maximum : `min(floor(S/L), floor((S−n)/(L−1)))`.

Pour k lots, le total des tailles d’origine peut aller de `kL + max(0,n−k)` à `kL + n(L−1)` : chaque ordre sans lot doit peser au moins une unité, et chaque reste vaut au plus L−1. Le signe est certifié seulement si les intervalles sont strictement séparés ou si ce sont deux valeurs uniques égales.

L’énumération confirme les 264 bornes et certifie **10 530 signes sur 17 424** résumés bid/ask. L’arrondi de l’agrégat peut être contredit dans **7 476** cas, y compris **582** dont le signe exact est certifiable. Exemple à L=100 : trois ordres de 60 s’annulent tous, face à une taille 150 qui laisse un lot ; arrondir les agrégats 180 et 150 ferait croire à une égalité.

**Ne pas imputer** cette correction à un carnet dont le nombre d’ordres n’est pas observé. Le résultat ne tient ni pour les ordres cachés ni pour le nouveau meilleur prix après disparition d’un niveau. En historique, marquer la rupture d’unité et isoler les périodes, sans la transformer en signal de recharge. Aucun prix, accès à un carnet ou score de direction. Rejeu : `node check.mjs`.
