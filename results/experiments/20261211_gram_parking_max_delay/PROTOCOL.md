# GRAM — même déplacement total mais attente maximale différente

Chaque symbole 0–4 demande une place parmi cinq, prend la première libre à droite ou échoue. Lire le même préfixe dans les deux sens, sans recoder les clôtures passées. Au premier préfixe 3–5 où les deux placements sont complets et le retard maximal diffère après un préfixe qui lui donnait la même valeur, fermer. L'ensemble des places remplies et la somme des retards doivent coïncider. Le témoin à somme et inventaire identiques ne voit pas le nouveau champ ; le témoin d'arrêt à premier débordement sépare la rareté des plafonds.

Fixture préspécifiée des 5^5 mots, identité sur mots constants, causalité sous suffixe, deux ordres du même inventaire et différence de fermeture. Aucun BTC. `node research/trame_parallel/gram_parking_max_delay.js`.
