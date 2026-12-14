# GRAM — le token précédent peut imposer un vrai motif d’ordre

Dans **313 389 paires synthétiques de même longueur et histogramme**, dont les tokens précédents ont 3 à 7 symboles, **17 868 (5,70 %)** sont des rotations non identiques du token précédent. Parmi elles, 5 244 sont aussi compatibles avec le miroir cyclique : une rotation n’est pas à elle seule une preuve d’orientation.

Ajouter au témoin simple les extrémités puis les comptes de transitions circulaires réduit les écarts, sans effacer le motif. À longueur 7, le témoin le plus riche laisserait **9 684 décisions** indécidables par majorité de cellule, sur 272 835 paires au même histogramme. À longueur 3, les extrémités suffisent ; à longueur 4, les 12 conflits du témoin riche tiennent à l'exclusion de la répétition exacte. **Contrôle secondaire, hors critère d’admission :** en retirant aussi la répétition exacte du dénominateur, les premiers vrais contre-exemples subsistent à cinq symboles (120 cellules mixtes), et il en reste 7 500 à longueur 7.

Exemple à cinq symboles : si le précédent token est `02122`, les candidats `12022` et `12202` ont les mêmes fréquences, mêmes extrémités et mêmes bigrammes circulaires. Seul `12202` est une rotation du précédent. L’information d’ordre est donc réelle même au-delà de ces témoins. Le suffixe et le renommage invariants passent ; ce test observe une paire à premier instant de longueur possible, il n’établit pas le comportement d’un parseur qui enchaîne plusieurs fermetures.

Rejeu : `python predecessor_cyclic_signature.py`. Un futur test de marché devrait comparer cette fermeture à des témoins de contenu et de longueur sur les mêmes dates, et geler le prochain décodeur avant d’ouvrir les cibles. Aucun prix, aucun score BTC.
