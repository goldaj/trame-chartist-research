# GRAM — la priorité empêche l'arbre de rester équilibré

3 016 fermetures sur 59 049 paires de mots (5,11 %), toutes à longueur 5. À elles seules, les égalités de priorité peuvent tromper le choix gauche glouton : il surestime encore la hauteur minimale sur 948 fermetures (31,43 %). Aucune fermeture sur les 729 mots à priorité constante. Le résultat ne dépend d'aucun suffixe.

Avec le codage `3×clé + priorité`, `[7,0,0,0,3]` ferme à cinq (hauteur minimale 4 contre 3 libre ; glouton 5). `[7,3,0,0,0]` ne ferme pas avec le même inventaire joint. Comme tous les événements sont à longueur 5, la durée de fermeture est un code binaire de présence sur cette fixture, et ne doit pas être interprétée comme variation de durée. Pas de signal de marché testé. [Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/gram_priority_tree_height.js) · [Mesures](metrics.json).
