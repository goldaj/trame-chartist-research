# GRAM · Le score ordinal n’est pas un état de parseur suffisant

| Mémoire du token ouvert | États | États ambigus | Préfixes avec vecteur de continuation exact, meilleur assignement possible |
|---|---:|---:|---:|
| Longueurs et dernier niveau | 123 | 109 | 1 302 / 4 096 |
| + histogramme des impulsions | 319 | 286 | 1 620 / 4 096 |
| Terminaisons minimales, centrées | 1 248 | 0 | 4 096 / 4 096 |

Le résumé ordinal peut rester un champ d'un token **fermé**. S'il faut le prolonger, même l'histogramme signé ne permet pas de choisir le successeur exact. La correction consiste à garder, pour chaque longueur atteignable, la meilleure terminaison (deux vecteurs, montée et descente). Les déplacer de l'origine absolue au dernier niveau permet ensuite d'insérer seulement les incréments futurs ; la recherche binaire met à jour chaque vecteur. Ce n'est pas une preuve de minimalité du nombre d'états. Le chiffre de reconstruction est un plafond de compression avec accès à la table des suffixes, pas une prévision.

4 096 préfixes × 16 suffixes vérifiés contre rejeu intégral, plus 256 vérifications des longueurs par énumération des sous-suites. Aucune donnée ni performance de marché. [Protocole](PROTOCOL.md) fixé au commit `55d89594df80da51c03fa066c829a7e3a3c5160b`, [mesures](metrics.json), [code](check.py), rejeu `python check.py`.