# Métronome fractionnaire : la grammaire se réduit aux deux premiers écarts

Sur 4 096 mots et 24 576 préfixes, l’intersection analytique des périodes et la recherche indépendante sur grille exacte concordent. Les **1 536 fermetures (37,5 %)** surviennent toutes au troisième tic. Exemple `0,2,3` : seule la période 1,5 reste possible.

**Équivalence.** Avec ±¼ bougie autour de chaque tic attendu, chaque écart observé doit être à ±½ de la période. Tant que les écarts sont constants, la période entière égale à cet écart convient. Au premier changement, un écart d’une unité force la période à exactement un demi-entier ; au-delà d’une unité, aucune période n’est possible. Si deux écarts identiques précèdent déjà le changement, leurs extrémités imposent ±¼ à la période : le demi-entier est alors impossible. On ferme donc si et seulement si les deux premiers écarts diffèrent d’une bougie. Dans le cas contraire, le préfixe ne fermera jamais par cette règle.

Ne pas compter comme grammaire distincte ni entraîner un modèle : le premier témoin local suffit et cette version n’exploite pas une mémoire rythmique. Aucun score BTC.