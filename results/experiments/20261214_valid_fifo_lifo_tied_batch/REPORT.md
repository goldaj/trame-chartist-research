# VALID · FIFO est déterminé, LIFO peut dépendre de l’ordre sous un même horodatage

Pour **3 645 configurations** d’un seul paquet suivant un stock connu, FIFO retrouve exactement un profil d’âges, quelles que soient les permutations. LIFO laisse **1 332** profils ambigus, tous couverts par les bornes testées rang par rang. Quand le signe ne change pas, le nombre minimal d’anciennes unités LIFO s'obtient en passant les opposées en premier ; le maximum en passant les compatibles en premier. Les survivantes anciennes sont un préfixe, et les éléments du paquet ont le même âge. Si le signe change ou s’annule, il ne reste aucune unité ancienne. Exemple : stock de six unités négatives, paquet de trois négatives et une positive ; LIFO peut garder les six, ou seulement cinq des anciennes.

C’est un changement possible d’âge malgré le même solde, pas un score et pas une preuve d’ordre de réception. L’état entrant est supposé connu ; ne pas appliquer ces bornes à plusieurs paquets indépendamment sans propager l’incertitude.

`python run.py` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).
