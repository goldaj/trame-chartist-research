# GRAM — Quantifier avant de soustraire peut masquer le choc hors source

Sur 289 combinaisons synthétiques, la source globale inclut exactement une sous-source. L’objectif structurel est de retrouver le signe du résidu qui exclut cette sous-source.

| Deux champs conservés | Signe hors source déterminé |
|---|---:|
| Signes du global et du membre | 30,80 % |
| Global et membre quantifiés sur cinq niveaux chacun | 55,71 % |
| Signes du global et du résidu calculé **avant** de quantifier | 100 % |

Par exemple global +5 avec membre +7, et global +7 avec membre +5, donnent les mêmes deux signes et les mêmes deux niveaux quantifiés. Les autres composantes reculent pourtant dans le premier cas et progressent dans le second. On compte 56 cas où les signes global et membre coïncident et le résidu est opposé. Conserver un résidu typé plutôt que traiter un membre et son total comme deux témoignages indépendants. Cette opération exige une inclusion exacte, le même horodatage et les mêmes unités ; sinon marquer le résidu inconnu plutôt que soustraire par défaut.

[Protocole](PROTOCOL.md) · [Calcul](check.mjs) · [Agrégats](metrics.json). Banc exhaustif sans données de marché ni gain prédictif.
