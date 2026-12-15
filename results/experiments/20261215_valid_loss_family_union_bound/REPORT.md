# J+1 : trois pertes, mais combien de corrections différentes ?

Sur les mêmes prix et cibles, aucune variante ne bat TWIN deux années de suite. Les chiffres par variante ne donnent toutefois pas le recouvrement exact de leurs corrections. On a calculé les bornes les plus serrées compatibles avec ces agrégats, en autorisant le sélecteur rétrospectif à changer à chaque origine.

| Année | TWIN | Minimum possible du plafond | Maximum possible du plafond | Origines |
|---|---:|---:|---:|---:|
| 2020 | 56,652 % | 59,601 % | 65,216 % | 366 |
| 2021 | 55,698 % | 58,906 % | 65,248 % | 365 |

**Les agrégats seuls ne tranchent pas :** les corrections peuvent se recouvrir assez pour que 60 % soit impossible, ou être assez différentes pour que le plafond franchisse 60 %. Les 65 % sont une borne, pas un score observé ; ils n’établissent même pas que le menu réel dispose de ces corrections. Mesure suivante : prendre l’union par classe des erreurs effectivement corrigées, avant d’entraîner un routeur.

Les effectifs par classe compatibles sont uniques à permutation près (155/211 et 178/187). Pour chaque allocation possible des réparations et dégradations, l’union minimale emboîte les ensembles et l’union maximale les sépare autant que le permettent les erreurs de TWIN. Aucun prix, sortie individuelle ni réserve utilisée. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `node check.mjs ../20261215_d1_offset_balanced_loss/metrics.json`.
