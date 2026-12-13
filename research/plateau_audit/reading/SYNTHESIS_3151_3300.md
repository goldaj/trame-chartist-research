# Synthèse 3151–3300 · Vérifiez ce qui change une décision

Périmètre : 150 rapports lus et fichés, [lots 0273](0273.md) à [0287](0287.md), corpus gelé à `9a36794b858a3a8cb605e88c2f3aa98447f4b132`. Cette synthèse compare des preuves, pas une moyenne de scores ; elle ne sélectionne aucun candidat ni aucune date. Réserve 2022–26 intacte.

## 1. Une frontière peut être réellement nouvelle sans modifier la prédiction

[3192](0277.md) : **14 299** formes M1 différentes mais **deux** décisions seulement diffèrent du témoin de durée ; 55,649 % sous CUT 55,714 %. [3255](0283.md) : **515** frontières avec certificats structurellement différents ; supprimer le champ laisse **zéro** différence de décision. [3286](0286.md) : leader par promotion graduelle, **26 806** frontières mais **326** changements de décision, sans score différent du repère à l'incertitude près. [3294–3295](0287.md) : **30 038** fermetures contre **3 327** fenêtres disjointes, changer ou masquer le côté du conflit ne change pas le score global. 3277 est l’inverse apparent : 44 motifs entraînables pour seuil nominal de 40, mais seulement 31 fenêtres disjointes. Un registre doit donc donner au moins trois nombres séparés : fermeture, activation, décision modifiée. Si la comparaison évalue la stabilité ou la significativité, ajouter les grappes ou le nombre de fenêtres disjointes, avec leur mode de calcul.

## 2. Interdire les comparaisons « forme fraîche contre témoin ancien »

[3265](0284.md) rapproche la lecture de o−2 h à o−2 min à origine fixe : +0,107 point brut, incertain. À o−2 min les **agrégats font 55,744 %**, la **forme 55,738 %**, les signes seuls 55,381 %. L’amélioration par rapport aux signes n’est pas une preuve par rapport à des agrégats aussi frais. [3283](0286.md) : à mêmes extrémités, 14 299 fermetures centrales et **3 091 unanimes** entre trois partitions. Cette sensibilité à une phase ne vaut pas trois sources indépendantes. [3300](0287.md) : un intervalle simulé par une mèche ne mesure pas un vrai délai de réception ; de même [3269](0284.md) masque artificiellement des signes, pas des trous du marché.

## 3. Identifier le degré de liberté qui explique l’écart

[3224–3228](0280.md) : comparer taille et durée d'apprentissage au même encodage, les modèles plus lourds ne dépassent pas la référence sur le lot. [3245](0282.md) montre que l'historique long peut aider le plus gros modèle contre lui-même tout en restant derrière le petit. [3267](0284.md) est une redondance algébrique : conditionnellement à la première opposition, la différence absolue égale la somme des magnitudes. [3292](0287.md) est une redondance statistique distincte : utiliser une clause du test interne pour décider du motif gonfle la couverture même sans accéder à l’étiquette BTC. Ne rien « rattraper » en modifiant le nombre d'essais sur la même période.

**Contrôle externe utile à la synthèse, hors de ces 150 rapports :** le [factoriel J+1 de normalisation](../../../results/experiments/20261213_d1_fixed_grammar_long_training_factorial/REPORT.md) récupère 3,22 points avec moments 2020 à même entraînement long et même pénalisation, sans gain contre TWIN. La [décomposition affine](../../../results/experiments/20261213_valid_d1_normalization_intercept/REPORT.md) montre que changer l’offset ou la pente isolément sature vers 50 % dans des directions opposées. Ne pas traiter des rééchelonnages différents comme la même règle.

## Prochain test discriminant

Figer les décisions de référence et les témoins sur les mêmes origines, délais, durée et budget ; ne présenter aucun gain causé par masque ou intercept. Tester sur une observation mieux attestée, par exemple des événements de transactions effectivement distincts et datés dont les bougies ne gardent pas l’information. Calculer d’abord le nombre **d’erreurs distinctes accessibles**, puis la qualité du choix à l’aveugle et hors apprentissage. Aucune grammaire de ces rapports n'a apporté une preuve d'atteindre 60 %.