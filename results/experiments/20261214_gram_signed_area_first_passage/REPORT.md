# GRAM — l'aire distingue l'ordre, mais pas au-delà du témoin retenu

Sur **65 536** chemins de huit pas, **29 744** atteignent le seuil d’aire et représentent **7 040 préfixes d’émission distincts** (un même préfixe peut avoir plusieurs suffixes). Deux pas vers la droite puis deux vers le haut produisent une aire de signe + ; l’ordre inverse, une aire de signe −. Le premier passage reste identique après ajout d’un suffixe, et des événements nuls ne changent pas le décompte en pas non nuls. L’inversion de la liste des pas inverse l’aire terminale sur tous les chemins, sans imposer un retournement du premier signal : 712 chemins retrouvent exactement le même premier signal après cette inversion.

**Contrôle principal : 0 groupe mixte sur 2 272.** Lorsqu’on fixe la durée en événements, le nombre de chacun des quatre pas, les deux extrémités du mot et le nombre de changements d’axe, le signe ne varie dans aucun groupe des préfixes émis. Le témoin reçoit le temps d’émission constaté : ce test ne dit pas qu’il sait **quand** le seuil sera franchi, ni que cette équivalence vaut au-delà de huit pas. Il dit que le signe n’ajoute pas de distinction à ce témoin sur ce lot, ce qui ne justifie pas un essai marché du signe seul.

`python signed_area_first_passage.py` reproduit le recensement. Fixtures et assertions passent, calcul sans donnée de marché ni réserve. Aucun score H+1 ou J+1.
