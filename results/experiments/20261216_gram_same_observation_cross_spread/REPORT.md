# GRAM — Deux séries identiques peuvent donner un faux écart si leurs dates diffèrent

À la cinquième origine, sur 59 049 paires de plans de disponibilité et 16 trajectoires, la différence des deux dernières observations connues est non nulle **536 544 fois sur 944 784 (56,8 %)**. En prenant seulement le dernier paquet arrivé, ce sont 545 760 cas (57,8 %). Les séries décrivent pourtant exactement le même chemin. Apparier la dernière date d’observation présente des deux côtés supprime tous ces écarts synthétiques.

Ne garder que les deux dernières valeurs si elles ont le même âge conserve 21 141/59 049 paires (35,8 %), alors qu’un point commun plus ancien est disponible pour toutes à cette cinquième origine. Dans 5 832 paires (9,9 %), même le minimum des deux dates les plus récentes manque chez l’autre source : il faut une vraie intersection, pas seulement la date la plus ancienne des deux derniers points. À la deuxième origine, 29 160 paires n’ont pas de point commun : le bon token est alors « manquant », pas zéro. La mutation de toutes les valeurs non reçues ne peut pas modifier le résultat commun.

Rejeu `python check.py`. Sur marché, conserver comme champs séparés la valeur comparable, la date appariée et l’âge/biais de disponibilité. Ne pas traiter des vrais cours fixés à des instants différents comme simultanés parce qu’ils partagent une date civile. Aucun score prédictif.

