# VALID · Géométrie du désaccord de diamètre

[GRAM](../20261211_gram_diameter_norm_witness_break/REPORT.md). Vérification indépendante de tous les témoins et de leur changement après transformation entière (x,y) → (x+y,x−y). Elle multiplie toute distance euclidienne au carré par 2, échange Manhattan et maximum à facteur positif près : max(|x+y|,|x−y|)=|x|+|y| et |x+y|+|x−y|=2 max(|x|,|y|). Les classifications sont donc équivalentes **après rotation et changement de coordonnées**, pas deux colonnes nouvelles à orientation fixe.

Sur les mêmes 65 536 mots, 96 fermetures Manhattan, 1 064 maximum, 24 en commun (au sens où les deux ferment, sans imposer même instant). À l'orientation initiale, les deux masques sont donc différents. Pour Manhattan, le diamètre euclidien au carré augmente toujours sur ce lot : 40 fois (+10,+2), 40 fois (+2,0), 16 fois (+4,0). Ces trois couples d'incréments ne sont pas un théorème au-delà de huit lettres. Important : un témoin qui suit seulement l'accroissement du diamètre peut expliquer les clôtures ; l'ajouter au rejeu avant de l'interpréter comme un effet du désaccord de témoins.

Deux replays identiques ; aucun score BTC. [Code](../../../research/trame_parallel/valid_diameter_norm_witness_break.py) · [Métriques](metrics.json).
