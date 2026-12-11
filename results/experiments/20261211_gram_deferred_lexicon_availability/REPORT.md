# GRAM · Le mot se termine avant qu’on puisse savoir qu’il est terminé

Le lexique contient les lettres seules et des mots de deux ou trois lettres, avec des préfixes partagés. À chaque lettre, garder un début de mot tant qu'un mot plus long reste possible ; au premier échec, émettre le plus long préfixe valide, **horodaté à la lettre qui révèle l'échec**, puis rejouer le reste du tampon à ce même instant. Ne pas émettre artificiellement le dernier tampon à la fin du fichier. Exemple : 01 est un mot et le préfixe de 012. Voir 01 ne permet pas de publier la coupe ; après 010, le mot 01 finit en 2 mais n'est disponible qu'en 3. Après 012, publier le mot de longueur trois.

## Synthétique

65 536 suites de huit lettres ; les sorties visibles aux instants successifs coïncident toutes avec les replays des préfixes. 357 654 tokens émis, dont 319 887 (**89,44 %**) à délai non nul dans le petit dictionnaire de fixture. Le témoin qui coupe au premier mot de plusieurs lettres change les frontières sur 22 128 mots. Deux replays identiques ; aucun score BTC.

## Rejeu prévu

Geler en TRAIN les 6 paires et 6 triplets les plus fréquents, calculés sur segments contigus, fréquence puis ordre lexicographique pour départager. Garder la date de disponibilité, pas la seule fin du motif. Témoins : lexique à mots courts avec la même frontière d'information, blocs fixes plus un retard apparié, lettres seules, lexique témoin avec fréquence ou codage détruit mais tailles fixées entre TRAIN et MONITOR. En ablation représenter le dernier token par durée seule, et mesurer la part du signal venant simplement de la dernière lettre révélatrice ; ne pas considérer un résultat rétrodatté comme un score admissible. [Code et apprentissage](../../../research/trame_parallel/gram_deferred_lexicon_availability.py) · [Métriques](metrics.json).
