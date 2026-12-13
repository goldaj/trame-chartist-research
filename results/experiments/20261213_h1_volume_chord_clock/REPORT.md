# H+1 · Les cordes prix-volume ferment souvent ; le contraste apparié est rare

| Année | Heures admissibles | Premières fermetures | Clés témoin à topologies distinctes | Tokens dans ces clés |
|---|---:|---:|---:|---:|
| 2020 | 8 783 | 4 828 | 6 | 15 |
| 2021 | 8 759 | 4 832 | 7 | 19 |

Les 228 clés communes aux années ne comptent **aucune clé où les deux topologies sont observées dans chacune des années**. Ce constat concerne l’appariement exact défini ici, pas l’existence de tout signal de topologie. Avec le volume retardé de cinq minutes, les premières fermetures restent presque aussi nombreuses, mais seules **2 431 heures en 2020 et 2 352 en 2021** ferment au même instant dans les deux règles. Même à frontière identique, la géométrie diffère 464/500 fois. Cette comparaison au retard ne garde pas les mêmes contenus et n'est donc pas le témoin exact.

Sur ces deux lots, une fermeture fréquente (≈55 %) ne fournit pas beaucoup de comparaisons qui isolent la topologie. Aucune valeur cible lue et aucun ajustement. Ne pas assouplir les groupes après coup pour annoncer une réplication : un autre canal ou un témoin moins riche devrait d’abord être défini à l’avance et testé séparément. Bougies de cinq minutes complètes seulement, ordre intra-groupe non inventé, deux fixtures passées. Clôtures UTC ; la première heure de chaque archive n’a pas les deux groupes de contexte requis. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json). Commande : `python replay.py <dossier M1 épinglé>`.
