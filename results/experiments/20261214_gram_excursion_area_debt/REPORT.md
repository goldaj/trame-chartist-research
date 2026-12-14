# Le retour à zéro ne rembourse pas toujours la surface de l’excursion

Sur **4 096** mots de 12 pas, le retour de niveau ferme au moins un token dans **3 172** (77,44 %). Le retour de niveau **et** de surface en ferme dans **610** (14,89 %). Toutes les frontières de la variante sont des retours de niveau ; elle ne revient jamais écrire une ancienne clôture (53 248 vérifications de préfixe et tous les miroirs passés).

La variante distingue **58 groupes sur 269** à histogramme, transitions et première clôture simple identiques. Par exemple, `+-+---------` ne rembourse pas son excursion avant la fin ; `+--+--------`, avec même histogramme et même premier retour à 2, la rembourse à 4. La première clôture dure 4, 8 ou 12 pas dans ce lot. En général, retour de niveau ⇒ n pair ; le niveau a la parité du numéro du pas, donc l'aire a la parité de n/2. Un retour double impose une longueur multiple de 4. Cette restriction est structurelle, pas une découverte sur le marché.

Avant transfert, comparer au même support et à des longueurs autorisées appariées, et mesurer si la rareté rend impossible un gain de plusieurs points. Rejeu `node fixture.cjs`. Aucun prix ou score.
