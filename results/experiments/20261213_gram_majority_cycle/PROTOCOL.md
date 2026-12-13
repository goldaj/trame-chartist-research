# GRAM — Cycle majoritaire et certificat de persistance

## Hypothèse
Sur trois canaux comparables (p. ex. rendements standardisés par leurs propres statistiques TRAIN), classer A, B, C à chaque observation clôturée. Les trois majorités par paires peuvent former un cycle : A bat B, B bat C, C bat A, ou l'inverse. À l'âge 3, émettre seulement une amorce si un cycle est présent ; à l'âge 5, confirmer s'il est toujours présent avec la même orientation. Sinon, émettre un symbole neutre à l'âge 5. Ne pas réétiqueter l'amorce à l'âge 3. Égalité ou donnée manquante : canal invalide, aucune fausse majorité ; sur le marché, masque et âge conservés. Blocs non chevauchants de cinq observations, origine UTC fixée, aucune sélection sur 2022–2026.

## Contrôles préspécifiés
1. Énumérer tous les mots de longueur 5 sur les six permutations strictes, compter les cycles à 5 et les certificats 3→5. Vérifier qu'un cycle persistant n'est pas réductible à la somme des rangs ni au sac des permutations.
2. Comparer à l'âge 5 uniquement : même durée et contenu élémentaire, témoin somme des rangs par actif, témoin multiensemble des rangs, et témoin cycle final qui ignore l'amorce. Vérifier la causalité en changeant les deux derniers caractères pour chaque préfixe et en contrôlant que le certificat n'existe jamais avant la cinquième observation. Contrôler aussi les mots inversés et l'échange B↔C.
3. Envisager un test sur marché seulement avec canaux d'origine réellement différente, disponibilité commune vérifiée, couverture TRAIN suffisante et mêmes origines pour les témoins. Garder CUT/TWIN et l'objectif 60 % séparés de la prédictibilité du certificat. Ne pas optimiser les durées sur MONITOR.

Les deux premiers exemples de collision ont été repérés pendant la conception ; l'énumération est un contrôle structurel exhaustif, pas une validation prédictive indépendante. Ne pas assimiler un rang à un rendement comparé brut entre marchés.
