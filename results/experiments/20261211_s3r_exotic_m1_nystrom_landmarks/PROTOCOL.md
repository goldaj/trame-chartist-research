# H1-1287 · Noyau gaussien approché sur les mêmes tokens M1

Avant fit. Reprendre exactement les champs et ancres de H1-1266/H1-1279. Remplacer le décodeur par un Ridge sur une approximation Nyström d’un noyau RBF. 64/256 repères temporels équidistants dans le TRAIN seulement, standardisation TRAIN et clamp ±4, gamma 1/11, seuil de valeur propre 1e−8, L2 .01 dans l’espace noyau, correction .5, seuil CUT inchangé. Comparer les périodes TRAIN 2013–16 et 2015–16 (plus de **données**, non nombre de passes), repères petits/grands, durée seule et bloc grossier. Principal préspécifié : 256 et historique long. Témoin linéaire et CUT. Même support MONITOR 43 800 origines.

Deux relectures CPU mono-fil, plafond 60 s chacune, métrique et intervalle par mois avant tout changement. Grammaire inchangée et réserve fermée. Pas de prix ni de résultats par cas publiés.
