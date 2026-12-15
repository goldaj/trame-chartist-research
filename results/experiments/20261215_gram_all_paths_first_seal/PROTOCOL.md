# GRAM · Frontière certaine malgré une erreur conjointe de plusieurs milieux

Définir un nouveau token : première frontière de deux baisses consécutives du log-milieu alors que les clôtures montent toutes strictement, **émise seulement si toutes les réalisations compatibles fixent la même première frontière**. Un choix unique localement sain n’est pas nécessairement la première frontière certaine du mot. Aucune hypothèse sur l’ordre haut/bas à l’intérieur d’une bougie.

Fixture exhaustive : cinq milieux entiers nominaux de −2 à 2, clôtures nominales strictement montantes et conservées, perturbation entière de −1, 0 ou 1 à chaque milieu, indépendamment. Le modèle d’incertitude est un produit cartésien, pas un modèle probabiliste ni un tick. Chaque état conserve milieu précédent, longueur du dernier mouvement baissier (0 ou 1 avant clôture) et première frontière (absorbante une fois trouvée). Dédupliquer les états, rejouer à chacun des cinq préfixes.
1. Comparer face à énumération exhaustive des réalisations, à chaque préfixe. Aucune information du préfixe suivant.
2. Comparer à nominal seul et à toutes perturbations d’une seule coordonnée. Mesurer notamment les faux certificats de stabilité de ce témoin, et distinguer « pas d’émission certaine » de « aucune émission possible ».
3. Vérifier la stabilité causale d’une frontière déjà certifiée et donner un contre-exemple synthétique du premier bord nominal si disponible. Si aucune différence témoin/produit, le dire.
Test de syntaxe borné, sans fit, sans évaluations financières. Précondition pour transfert : borne instrumentée de l’incertitude plutôt qu’amplitude choisie par score.
