# VALID · Appariement de motifs: témoin maximal distinct

Un solveur exhaustif sur chaque préfixe autorise toute preuve de correspondance et le fait de ne rien consommer. La file, qui consomme d’abord l’ouverture admissible la plus ancienne, égale cet optimum sur 52 488 tests (3^8 mots, expirations 1 à 4, préfixes 4 et 8). Les types disjoints s'analysent séparément avec la même durée de vie.

Argument d'échange : au premier appariement qui préfère une ouverture récente, remplacer par l'ancienne. Si l'ancienne aurait été consommée plus tard, la récente y est encore valide (elle expire plus tard) et peut la remplacer. Si aucune paire n'est produite alors que l'une est disponible, déplacer à l'instant courant une éventuelle utilisation future de l'ouverture, ou ajouter la nouvelle paire. L'optimalité du nombre de paires ne signifie ni égalité des heures de clôture ni qualité de prévision. Elle implique qu'un témoin de fréquence/durée des clôtures est indispensable avant de conclure à un effet de l'appariement.

[Code indépendant](../../../research/trame_parallel/valid_pending_match_optimal.py). Aucun marché utilisé.