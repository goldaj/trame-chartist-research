# H1-1292 · Chaque paire de tokens choisit la prochaine coupe

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/two_token_scheduled_bands_h1_1292.py). Deux replays identiques sur 43 800 origines éligibles, 35 044 TRAIN long ; segments continus et seuls tokens déjà clos à t−3 h. Règle connue dès l'ouverture du token, aucun routage a posteriori.

- **55,581 % contre 55,714 %** CUT, −0,133 point ; IC95 % apparié [−0,253;−0,013] point ; Brier pratiquement inchangé, 0,245640 contre 0,245642. **808 décisions modifiées (1,84 %)** ; l'effet dépasse la seule fermeture d'un motif rare, mais dans la mauvaise direction.
- Aucun des six témoins ne dépasse CUT : coupe fixe sur quatre lettres 55,698 %, seuil statique 55,653 %, alternance fixe 55,639 %, tirage sans mémoire aux fréquences TRAIN 55,613 %, dernier token comme seule mémoire 55,567 %. Durée et âge au même masque dynamique : 55,691 %.
- 10 887 frontières pour la règle dynamique contre 10 736 pour le témoin sans mémoire ; intersection 5 112 sur une union de 16 511 (30,96 %). Large différence de segmentation malgré un rythme global comparable, sans bénéfice prédictif. 2015–16 seul donne 55,611 % et l'extension 2012 donne 55,308 % : pas de promotion.

[Métriques](metrics.json). Réserve fermée.
