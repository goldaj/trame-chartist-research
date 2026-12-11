# Le test par suppression retrouve exactement les dernières ancres

Une position est dans toutes les chaînes croissantes maximales si et seulement si la retirer réduit la longueur maximale. Ce test indépendant retrouve exactement les **40 248 fermetures** sur **524 288 préfixes**. Immédiatement avant la fermeture, on peut perdre plusieurs ancres à la fois : une dans 24 467 cas, deux dans 13 972, trois dans 1 804, et quatre dans 5 cas.

Il ne suffit donc pas d’encoder un simple dernier pivot ; et sur 6 607 mots qui ferment, l’instant n’est pas celui où apparaît une autre fin à longueur maximale. La comparaison par suppression est un contrôle, pas une grammaire supplémentaire. Aucun score BTC.