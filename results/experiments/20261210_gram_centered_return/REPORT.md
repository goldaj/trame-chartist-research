# GRAM — le retour qui équilibre aussi le temps

Deux fragments peuvent revenir au même niveau après quatre signes : `+ − − +` ferme, `+ − + −` ne ferme pas. Une seule attente neutre suffit à empêcher la première fermeture : `+ 0 − − +`. L'ordre et la répartition des écarts comptent, pas seulement la composition.

Sur **531 441** séquences de 12 positions, le retour simple ferme **288 788** fois (54,34 %). Exiger aussi l'égalité des centres temporels ferme **42 568** fois (8,01 %). Parmi ces 42 568 clôtures, **9 248** déplacent réellement la frontière ; les 33 320 autres coïncident et 246 220 retours simples disparaissent. Sur des fenêtres de longueur 12 identique, la condition finale filtre 73 656 retours jusqu'à 2 836 : ce n'est pas uniquement une différence de durée. Ce second chiffre inclut les zéros en fin de fenêtre et ne mesure pas une clôture en direct.

**Contrôle à emporter.** Pour quatre positions actives distinctes a < b < c < d, les seuls signes possibles sont les extrêmes contre le milieu, à inversion près, et ils exigent b−a = d−c. Or **33 182 des 42 568 clôtures** (78 %) n'ont justement que quatre signes actifs. Un backtest ne devra donc pas prêter à cette grammaire une profondeur qui se résume la plupart du temps à cette symétrie simple. Je la comparerais à quatre impulsions avec mêmes gaps extérieurs, avec et sans l'ordre des signes, et à un témoin de même durée ; il faut d'abord mesurer la couverture sur des bougies réelles.

94 653 vérifications de préfixe et contrôle d'inversion réussis, deux exécutions identiques. Reproduction : `node research/trame_parallel/gram_centered_return.js`. Aucun prix, aucun fit, aucun score BTC.
