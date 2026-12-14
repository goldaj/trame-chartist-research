# GRAM · Les trois phases annulent le rythme sans fixer son ordre intérieur

[Protocole](PROTOCOL.md) · [Code](check.js) · [Comptes et exemple](metrics.json)

Sur 262 144 chemins, 5 332 ferment aux sommes de phase égales et non nulles (2 304 au sixième pas, 3 028 au neuvième). Le signe de la somme commune est toujours celui du mouvement net : ce n’est pas un nouveau symbole de direction. La comparaison des trois moments intra-phase donne 2 064 polarités non nulles. Le témoin trié sur les mêmes inventaires intra-phase ne donne aucune polarité non nulle sur cet alphabet.

**Conséquence de conception.** Au pas 6, chaque phase contient deux lettres. Pour une même somme non nulle et l’alphabet ±1, ±2, la seconde lettre (et donc le moment) ne prend au plus que deux valeurs. Trois phases ne peuvent donc pas avoir trois moments distincts : ces 2 304 émissions sont toutes d’orientation zéro. Rendre ce test utile en marché demanderait de conserver les zéros comme états ou geler une règle distincte de fermeture, pas d’attendre rétroactivement les seuls fronts qui donnent un signe.

Le signe des moments résiste à une permutation cyclique des phases et au renversement global des chemins fermés, mais s’inverse lorsqu’on renverse séparément l’ordre à l’intérieur des phases. Explication : les sommes de phase étant égales, inverser un cycle réduit chaque moment à une constante commune moins le moment initial ; la permutation inversée des phases lors du retournement global compense cette inversion. Le contre-exemple garde front et inventaires, avec signes opposés. C’est une information d’ordre, ni une direction du prix, ni un score prédictif.
