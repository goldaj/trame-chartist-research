# VALID · complément binaire et excès scellé

Pour x sur n rangs, le rang supérieur est nul ou vaut +1 ; −1 ne permet pas de représenter un x positif avec les rangs restants. Si le rang supérieur vaut +1, les n rangs portent x−2ⁿ ; changer le signe donne le même coût pour le complément 2ⁿ−x. Le coût ouvert est donc le minimum du coût scellé d’origine et de 1 + coût scellé du complément. **2 046 couples valeur/largeur** concordants. Ajouter un zéro de poids fort efface l’écart dans les 1 022 cas vérifiés.

Aux **298 premières coupes** du banc, le déficit vaut toujours exactement deux. La chaîne terminale de 1 a longueur 3 dans 79 cas et 4 dans 219. Remplacer la porte par « quatre 1 terminaux » retrouve exactement 219 dates mais ne retrouve pas les 79 autres au même instant. Ce témoin plus simple n’est donc pas un alias exact. Pas de nouveau gain, ajustement ou identifiant. Deux résultats identiques (`node research/trame_parallel/valid_binary_carry_complement.js`).
