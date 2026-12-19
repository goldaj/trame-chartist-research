# Composition causale des enveloppes d’excursion

Suite distincte de la composition par sommes : prédire n’est pas l’objet de ce test. Hypothèse : une enveloppe (minimum et maximum des préfixes, zéro inclus) doit rester liée à sa somme pour reconstruire une enveloppe parent. Un témoin conserve les mêmes marges, mais perd leur association.

- Cohorte exhaustive : 81 chemins de quatre pas dans {-1,0,1} et 16 masques binaires ; deux enfants de longueur 2. Un masque à 1 cache le pas. Aucun tirage. Donner aux deux méthodes la somme exacte du parent à sa clôture ; elle est interdite avant cette clôture.
- Référence : énumérer les chemins compatibles avec les pas visibles et la somme parent. Candidat : composer les triplets (somme, minimum, maximum) des enfants, avec translation du deuxième par la somme du premier. Témoin : croiser les sommes enfant possibles et les enveloppes enfant possibles indépendamment, puis appliquer le même filtre et la même composition.
- Compter ensembles parents discordants, enveloppes ajoutées ou exclues, première illustration. Réussite technique si le candidat égale la référence dans les 1 296 cas et que le témoin diverge au moins une fois sans exclure de référence. Deux exécutions identiques, un CPU, moins de 60 s. Aucun prix, aucun score de prévision, aucune promotion marché ou accès à la réserve.
