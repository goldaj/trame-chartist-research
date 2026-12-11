# H1-1295 · Mots à date de disponibilité explicite

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/deferred_lexicon_availability_h1_1295.py). Deux replays identiques sur 43 800 origines, 35 044 TRAIN long, un lexique fréquent gelé sans étiquette. 5 746 mots immédiats et 16 710 décalés d'une heure dans la tranche lexicale TRAIN (74,41 % décalés) ; délai de deux heures possible sur la fixture mais pas constaté pour ce lexique TRAIN. Dans le flux évalué, lire uniquement les mots dont la décision d'émission est visible à t−3 h.

- **55,547 % contre 55,714 %** CUT, −0,167 point ; IC95 % apparié [−0,296;−0,044] point. Brier 0,245679 contre 0,245642 ; 652 directions changées (1,49 %).
- Paires fixes 55,606 %, paires fixes à délai apparié 55,603 %, lexique par association 55,665 %, découpe lexicale plus courte 55,665 %. La dernière lettre disponible seule donne 55,707 % ; l'associer au lexique ne restaure pas CUT (55,589 %). Ces témoins ne sont pas de nouveaux candidats promus.
- 29 188 instants d'émission distincts sur la grille, 14 624 en commun avec les paires fixes à retard contrôlé. La différence de découpage est réelle ; elle n'améliore pas la direction. Réserve fermée.

[Métriques](metrics.json).
