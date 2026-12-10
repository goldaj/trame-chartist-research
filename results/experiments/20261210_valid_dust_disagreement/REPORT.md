# VALID · RETURNDUST : ne pas confondre longueur d’apprentissage et horodatage

Audit des sorties déjà gelées de H1-942 : comparaison du même mot avec ou sans le centroïde temporel, à durée d’apprentissage identique. Sur 43 800 origines, le champ temporel change **5 décisions** avec le TRAIN long (2 corrigées, 3 dégradées) et **3** avec le TRAIN court (0 corrigée, 3 dégradées). Δ précision équilibrée long : −0,0022 point (IC apparié [−0,0116 ; +0,0070]) ; court : −0,0067 point ([−0,0155 ; 0]). Brier légèrement moins bon avec le champ dans les deux cas. Aucun indice qu’il devienne utile en allongeant l’apprentissage sur ce corpus. Ne pas réoptimiser le centroïde sur MONITOR.

Pas de fit, pas de publication de sorties par cas, réserve fermée. Rejouer H1-942 selon son rapport pour reproduire l'archive privée, puis exécuter `python research/trame_parallel/valid_dust_disagreement.py <archive>`. Deux relectures CPU identiques.
