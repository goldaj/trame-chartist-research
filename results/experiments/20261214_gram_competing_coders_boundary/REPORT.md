# GRAM — un changement de codeur déclenché par les préfixes, pas par l'heure

Deux codeurs fixes prédisent le symbole suivant en répétant soit le symbole précédent, soit celui d'avant. C'est uniquement **sur leurs désaccords** que la preuve accumulée change. En unités de log(3), le solde d'un préfixe se réduit exactement à c011+c100−c010−c101. On doit donc ajouter le témoin par **histogramme préfixe**, pas créditer la vraisemblance d'une information qu'elle n'a pas créée.

Sur **4 096 mots** de longueur 12, la frontière ferme **2 342 fois** ; dans 144 cas l'orientation est neutralisée ensuite à longueur 12, et dans 16 elle est inversée par la décision terminale. Le premier passage reste distinct du simple vote terminal, même à compte total des triplets égal. `000000010100` et `000000101000` ont les mêmes triplets comptés, 4 compétitions et solde final −2, mais coupent aux pas 12 et 11.

Étape justifiée : tester couverture et même durée contre un témoin qui sait à quel préfixe sont apparus les quatre triplets, avant de chercher un gain de direction. Cette règle choisit un **codeur de symboles**, pas un prédicteur H+1/J+1 et pas un arbitre qui connaît le marché futur. Aucun essai prix ou score.

Reproduction : `python gram_competing_coders_boundary.py`.
