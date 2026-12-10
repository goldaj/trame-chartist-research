# GRAM · Récurrences en désaccord

Si une règle affine de retard 1 xₜ=a·xₜ₋₁+b est appliquée **dès le premier couple**, alors xₜ=(a+1)·xₜ₋₁−a·xₜ₋₂ à chaque pas suivant. Ses continuations sont donc incluses dans celles de la règle linéaire de retard 2 : la coupe par désaccord strict est impossible. Sur les **2 541 préfixes ayant un modèle affine cohérent depuis le premier couple**, aucune violation. Les 594 désaccords observés en ignorant le premier couple pour les deux familles ne prouvent pas une différence avec initialisation alignée.

Avec une règle affine qui saute une lettre, xₜ=a·xₜ₋₂+b, on observe **486/2 187** mots avec un vrai désaccord alors que les deux familles gardent chacune une règle. Après le préfixe `0110`, la règle linéaire autorise seulement 2 et la règle affine à retard 2 seulement 0. Deux rejeux, aucun marché ; avant fit, isoler la coexistence sans désaccord et le masque où l’une des règles a déjà échoué.
