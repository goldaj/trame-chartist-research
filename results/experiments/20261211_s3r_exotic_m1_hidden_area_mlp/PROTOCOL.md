# H1-1279 · Un MLP à taille et durée croisées, token minute constant

Avant fit. Reprendre exactement les 11 champs M1 de H1-1266/H1-1249, support commun 43 800 origines, TRAIN 2013–16, mêmes ancres et CUT. Réseau à une couche tanh et sortie linéaire en correction centrée : largeur 8/32 (105/417 paramètres), 8/32 passes complètes, graine 20261211, Adam .002, minibatch 512, L2=1, aucun arrêt anticipé, centrage et normalisation TRAIN seuls clamp ±4. Même alpha .5 sur CUT. Témoin linéaire, même grille à durée seule, et plus grand décodeur sur bloc grossier. Plus grand et plus long est principal, non choisi sur MONITOR. Grammaire inchangée.

Deux relectures CPU un fil, ≤60 s chacune, mêmes données, repères, empreintes, version, comparaison quantitative et intervalle mensuel apparié. Pas d’accès à la réserve ni de sorties par cas publiées. Un changement de tête ne constitue pas une grammaire supplémentaire.
