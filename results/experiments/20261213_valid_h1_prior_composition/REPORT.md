# VALID — Les heures stables expliquent une grande partie de l’écart de seuil H+1

Les seuils des deux banques sont reproduits bit à bit sur **35 mois**. Les heures d’ajustement de CUT sont toutes incluses dans OOFSEED, mais CUT applique une règle d’activité et de continuité plus stricte. Elle retire **21,67 à 50,21 %** des heures d’apprentissage selon le mois ; **47,04 à 47,54 %** de ces heures écartées ont une clôture strictement inchangée. Le label des deux banques reste « hausse stricte » : la stabilité appartient donc à la classe non-hausse.

Pour le dernier pli, décembre 2016, les 33 735 heures communes comprennent **632 stables** (1,87 %) et **17 093 hausses** (50,67 %). Les 9 332 heures supplémentaires OOFSEED comprennent **4 436 stables** et seulement **2 606 hausses** (27,93 %). Leur ajout ramène le seuil de 50,67 % à 45,74 %. La séparation taille/vitesse est exacte : écart = part écartée × écart des fréquences de hausse entre groupes. On n'a besoin d'aucune révision du label pour expliquer la différence.

Conserver l’activité et la règle de cohorte comme partie intégrante du modèle : il ne suffit pas d'aligner les dates d'évaluation. Ce contrôle n'isole pas des causes économiques du régime ou de la stabilité, ne requalifie pas les heures écartées et ne change aucun seuil.

[Protocole](PROTOCOL.md) · `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 python run.py` après génération des deux banques internes. Aucun score de modèle, aucun label de réserve.