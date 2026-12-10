# GRAM · MOT-TARIF

Figer les effectifs des mots de longueur 2/3 dans un premier fragment de cinq lettres. Comparer coût global minimum à une lecture locale choisissant le meilleur coût par lettre, avec mots atomiques à 9 unités, motifs à 9+3×longueur−3×⌊log₂(effectif)⌋. Première amélioration stricte à partir de trois lettres du second fragment. Contrôles : prix fixé sans fréquence, coût unitaire pour tous, et lexique de fréquences renversé. Mêmes 59 049 mots à dix lettres, deux exécutions. Aucun prix de marché ni fit. Les tarifs sont des pénalités synthétiques, pas un vrai code préfixe.
