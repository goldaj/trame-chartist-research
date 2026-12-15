# H+1 — L’amplitude mieux prédite ne déclenche pas de correction du sens

Deux lots de 17 520 h, mêmes probabilités CUT. La règle examine le sens prévu, et éventuellement un état « forte amplitude probable », puis ne retourne CUT que si l'erreur passée dépasse le seuil fixé sur au moins 150 cas admissibles. L’état amplitude vient de la distribution produite **avant** de connaître la vraie amplitude.

Le modèle contextuel détecte 2 659 puis 11 146 heures d’amplitude probable, contre 2 957 puis 11 171 pour la fréquence roulante simple. Pourtant **aucun des trois routeurs ne modifie une seule direction**. Scores identiques à CUT, 57,27 % puis 55,31 %, IC de différence [0 ; 0] parce que les décisions sont identiques, non preuve d’absence de relation. Ce verrou ne délivre pas de convertisseur utile entre qualité d’amplitude et précision du sens. Ne pas assouplir les conditions après avoir vu les réponses.

L'altération des labels futurs laisse les premières décisions intactes ; la mise à jour des compteurs est gardée une heure. Aucun accès à la réserve ni changement de cible. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
