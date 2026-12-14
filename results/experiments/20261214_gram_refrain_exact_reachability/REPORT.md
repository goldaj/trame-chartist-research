# GRAM · Support discret exact en quelques milliers d’états

Protocole préalable 03b248f0be25a6e285d163598cac1c7a87c1e7f3. Sur **6 561 mots de 8 paires** et **59 049 préfixes** (y compris vide), l’automate et l’énumération des complétions donnent exactement les mêmes sorties. Dans **860 mots**, remplir l’intervalle entre minimum et maximum ajouterait des valeurs impossibles.

Pour un couple (run en cours r, maximum m), un accord donne `(0,m)` et un désaccord donne `(r+1,max(m,r+1))`. Une paire inconnue déclenche les deux transitions ; les états identiques sont fusionnés. Par induction sur le préfixe, cela conserve l'ensemble possible des maximums si les paires inconnues ont des complétions indépendantes. Les dépendances de source ne sont pas encodées et pourraient réduire le support. Les bornes restent utiles, mais le milieu n’est pas automatiquement réalisable.

À 144 paires toutes inconnues, **5 329 états** au maximum contre `2^144` complétions ; maximums possibles 0–144. Un motif de gardes espacées de sept n'atteint que 26 états et borne le run à 6. Le certificat est algorithmique, pas une validation des prix ou d'un signal. Aucun marché, fit ni réserve et pas d’imputation.
