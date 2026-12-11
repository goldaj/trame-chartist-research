# GRAM — Le meilleur chemin n’implique pas l’état le plus probable

Filtre jouet, deux états cachés symétriques (initialement 1:1), transition de maintien/changement 5:1, émissions entières des trois lettres [3,2,1] pour l’état bas et [1,2,3] pour haut. À chaque lettre du préfixe, comptabiliser, pour chaque état terminal, le poids du meilleur chemin et la somme des poids de tous les chemins. Première clôture à 4–9 si les préférences terminales de ces deux lectures sont strictement opposées. Pas d’ajustement des paramètres ni de lissage rétrospectif ; lire depuis le début du préfixe.

Exhaustif sur 19 683 mots, deux relectures. Contrôle sans mémoire (transition 1:1), inversion des lettres, stabilité sous futurs constants et une collision clôture/non-clôture à mêmes extrémités, durée et histogramme. À la collision, recalcul naïf en énumérant les chemins. Pas de modèle de marché ni prévision validée.
