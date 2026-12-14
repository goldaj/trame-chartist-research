# GRAM — le contexte crée une frontière distincte, mais rare

Sur les **19 683 mots** de neuf symboles, la clause de surprise relative se ferme sur **468 (2,38 %)**. Première fermeture au septième symbole (54 mots), au huitième (108) ou au neuvième (306). Les comptes sont ceux du préfixe avant le symbole déclencheur. Une permutation globale des noms de symboles et l'ajout d'un suffixe après émission gardent la frontière inchangée dans les fixtures exhaustives.

**Contre-exemple.** Les préfixes `001111` et `010111` ont deux 0, quatre 1, même premier et dernier symbole, et trois départs depuis 1 déjà connus. Sur le prochain 0, seul le premier ferme : son historique ne contient pas la transition 1→0, celui du second la contient déjà. Le témoin à histogramme, durée et quantité de contexte identiques ne peut pas les départager.

Pour les préfixes encore ouverts à 6/7/8 symboles, **6/24/75** cellules contiennent une frontière et une non-frontière pour le même candidat ; le témoin sans ordre ne corrige en moyenne aucune fermeture de plus qu'une règle toujours silencieuse sur cette grille. Inverser le seul intérieur du préfixe change **12/24/300** décisions de frontière sur les paires encore ouvertes dans les deux sens, sans changer l’histogramme. L’activation reste rare, et ce n’est ni une inférence directionnelle ni la probabilité réelle d’un prochain symbole.

Avant un pilote marché, vérifier sur une alphabet fixé et des préfixes pré-2022 que ce mot apparaît hors des phases déjà couvertes. Il faut un témoin à couverture identique et distinguer l'innovation qui ferme un token de la prévision du token suivant. `python contextual_surprise_clause.py` produit le recensement. Aucun prix, aucun score BTC.
