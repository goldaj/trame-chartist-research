# GRAM · Une bougie D1 voit le démenti d’un pont, pas son heure

Le [pont d’ouverture](../20261211_gram_pause_bridge/REPORT.md) est démenti si le chemin passe sous l’ouverture après un écart positif, au-dessus après un écart négatif. Sur **1 458 chemins synthétiques** à six pas, les extrêmes d’une bougie terminée détectent exactement les **924** démentis. En ne gardant que la clôture, on en manque **336 (36,36 %)** : la variation a effacé l’excursion. Mais **48/68** groupes OHLC avec démenti admettent plusieurs instants de premier passage.

Une source D1 qualifiée peut donc alimenter un token « démenti observé » **après** disponibilité de la bougie, sans imputer une heure intra-séance. Un flux minute qualifié est nécessaire pour exploiter la première frontière à cette échelle. Les taux ci-dessus caractérisent uniquement la fixture, sans conclusion de marché. [Protocole](PROTOCOL.md) · [Code](pause_bridge_ohlc.cjs). Aucun fit ni score.
