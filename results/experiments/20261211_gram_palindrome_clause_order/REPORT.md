# GRAM — Clauses palindromiques et ordre des voix

Deux rejeux identiques sur 59 049 mots ternaires. **17 454 clôtures** : 972 à longueur 6, 6 750 à 8 et 9 732 à 10. Les trois extensions constantes testées n’effacent aucune clôture. Les coûts du parseur se calculent sur le seul préfixe fermé ; l’ordre pair puis impair est recalculé seulement pour les préfixes candidats, jamais pour un token déjà fermé.

Collision `0000011022` et `0000021102` : mêmes extrémités, histogramme, durée et longueur du plus grand palindrome contigu (5). Les coûts chronologique/pair-impair sont pourtant 3/6 contre 5/2, donc le sens s’inverse. Ce test n’est ni un palindrome unique, ni un recalage de la symétrie autour de midi. À contrôler à durée, histogramme et longueur maximale appariés avant toute conclusion sur une valeur prédictive. Aucun marché testé, pas de nouveau décompte ici.

Reproduction : `node research/trame_parallel/gram_palindrome_clause_order.js`.
