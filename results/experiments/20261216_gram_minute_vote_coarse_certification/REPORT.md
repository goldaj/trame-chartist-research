# GRAM — La variation absolue récupère une partie du vote minute perdu à l’agrégation
Sur **390 625** chemins synthétiques de deux blocs, une sortie n’est certifiée que si tous les chemins compatibles avec le résumé donnent la même paire de votes fins.

| Résumé connu après fermeture | Chemins où les deux votes sont certifiés |
|---|---:|
| Déplacement de chacun des blocs | 59 536 (15,24 %) |
| Déplacements + variation absolue totale | 102 197 (26,16 %) |
| Déplacements + variation absolue propre à chaque bloc | 156 025 (39,94 %) |

Exemple de collision malgré la variation par bloc : `+1,+1,0,−2` et `+2,0,−1,−1` ont un déplacement nul et une variation absolue de 4. Le vote est positif pour le premier et négatif pour le second. Le signe du déplacement donne un mauvais token sur **31,57 %** des chemins testés ; sur ce banc précis, cela passe par un zéro d’un des deux côtés, jamais par un renversement direct d’un signe non nul. Cela ne vaut pas pour des blocs plus longs ou des mouvements plus grands.

Ne pas traiter « vote ambigu » comme « vote neutre ». La prochaine comparaison marché peut utiliser `certifié / ambigu` à support égal si les vraies variations sont disponibles à la clôture. Les pourcentages ci-dessus quantifient une récupération de structure, **pas** la prévision du marché. [Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](metrics.json).
