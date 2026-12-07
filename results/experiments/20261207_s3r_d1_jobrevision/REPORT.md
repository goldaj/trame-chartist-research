# D1-315 JOBREVISION — annonce d'emploi et révision recoupées

[Protocole](../../../research/s3r_d1/PROTOCOL_315_JOBREVISION.md) · [Code](../../../research/token_grammar/jobrevision_d1.py) · [Mesures](metrics.json)

Dans les deux préfixes locaux BLS ([7 septembre](https://www.bls.gov/news.release/archives/empsit_09072018.htm), [5 octobre 2018](https://www.bls.gov/news.release/archives/empsit_10052018.htm)), l'embargo annoncé est à 12 h 30 UTC. La valeur de départ citée en octobre pour la variation de l'emploi salarié non agricole **d'août** recoupe exactement la variation publiée en septembre. Elle est révisée de **+34,33 %** relativement à la variation initiale : ce n'est ni +34,33 % d'emplois ni la variation de septembre. Ne pas injecter la révision d'octobre au moment de la publication de septembre.

Deux archives passent le garde d'en-tête (qui ne prouve pas l'heure de diffusion effective), trois fixtures, deux sorties identiques. Zéro appel réseau pour le calcul, aucune nouvelle série, aucun ajustement ni accès à la réserve.
