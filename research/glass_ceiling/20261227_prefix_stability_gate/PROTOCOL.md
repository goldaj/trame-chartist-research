# Préenregistrement : preuve de stabilité causale des frontières

Les stratégies à règles dynamiques doivent produire des événements immuables au fil de l'eau. Un test de présence des dates ne suffit pas : une fermeture peut être reculée après avoir vu la bougie suivante. Tester sur mots binaires de longueur 0–8 exhaustifs, indépendants du marché. Pour tout mot complet w et préfixe p, comparer la liste ordonnée des événements de parse(p) à celle de parse(w) dont **date d'émission déclarée** est ≤ |p|. Comparer bornes, règle, mot, date. Les tokens non clos restent en état provisoire, pas dans la liste.

Quatre implémentations définies à l'avance :
1. FIX2 : chaque deux bits ; pas de clôture provisoire.
2. DYN : premier token fermé au premier doublet égal, ou à longueur quatre ; puis règle choisie à la fermeture précédente : dernier bit 0 -> attend premier doublet égal ; dernier bit 1 -> attend premier doublet différent ; plafond quatre. Aucun changement de règle avant fermeture. Date émission = fin.
3. DYN-FLUSH : même algorithme, mais clôture la fin incomplète comme événement définitif (témoin volontairement incorrect).
4. RUN-RETRO : ferme les runs au premier changement de bit, mais antidate l'émission à la fin du run précédent ; pas de flush. Témoin volontairement incorrect.
5. RUN-CAUSAL : même fermeture réelle, date d'émission = premier bit divergent (fin+1); pas de flush.

Les cinq modes doivent reconstruire exactement le préfixe clos, respecter fin≤émission, règles définies. Attendu : FIX2, DYN, RUN-CAUSAL passent toute comparaison ; DYN-FLUSH et RUN-RETRO échouent au moins une ; le contrôle fin≤émission seul ne détecte pas les antidatages. Compter paires et échecs, premier contre-exemple synthétique, rien de prix ni de marché. Budget 60s mono CPU. Pas de score ni de promotion. 
