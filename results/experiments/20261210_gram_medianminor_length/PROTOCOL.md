# GRAM · Support théorique des médianes unanimement opposées

Calculer la somme minimale d’un préfixe dont toutes les fenêtres de cinq symboles ont une médiane strictement positive. État de DP : quatre derniers signes, somme minimale du préfixe. Vérification exhaustive binaire aux longueurs 5 à 18, puis DP jusqu’à 120 ; le binaire donne la borne pour les ternaires, car remplacer chaque zéro par −1 n’altère pas une médiane déjà strictement positive et ne peut augmenter la somme. Déduire séparément un plafond universel en partitionnant en blocs de cinq. Aucun cas marché, aucun fit.
