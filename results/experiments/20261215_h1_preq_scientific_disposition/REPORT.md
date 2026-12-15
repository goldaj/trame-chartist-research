# H+1 — Décision après le test du prochain token appris à chaque clôture

**Conserver la boucle et séparer le sens de l’amplitude ; ne pas promouvoir le modèle en ligne comme gain directionnel.**

- [Disponibilité du contexte](../20261215_h1_preq_token_receipt_stress/REPORT.md) : sur 17 520 h en 2018–19, le gain de Mouvement en token exact est de +3,08 points en nominal, +3,12 avec une heure de retard sur les mises à jour seules et +0,49 si l’on retarde aussi le dernier token d’entrée (IC [−0,30 ; +1,35]). Cette heure est un scénario, pas une latence relevée.
- [Factorisation avec CUT](../20261215_h1_preq_cut_factorization/REPORT.md) : sur le même support temporel, le sens de CUT reste inchangé. Le top-1 passe de 43,09 % à 43,26 % (incertain) et la perte probabiliste baisse de 1,24627 à 1,21624 grâce à l’amplitude. Ne pas comparer ces niveaux bruts à ceux du bras précédent, qui attribue le sens autrement.
- [Témoin des lots](../20261215_h1_preq_feedback_batches/REPORT.md) : faire arriver la même série de réponses en lots puis inverser l’ordre de traitement change le top-1 de moins de 0,06 point, sans gain établi. C’est l’arrivée du contexte, et non le tri des mises à jour déjà reçues, qui mérite la prochaine mesure.
- [Témoin rythmique](../20261215_h1_preq_rhythm_phase/REPORT.md) : aucun des trois codes de huit signes ne bat le compteur simple du prochain token exact. Le résultat synthétique sur la phase n’est pas reproduit en marché.

**Prochaine vérification :** journaliser séparément émission, réception du contexte et réception de la cible, et conserver chaque distribution déjà émise avant d’apprendre. Sur un nouveau protocole préfixé hors réserve, comparer à un compteur causal du dernier historique et à CUT pour le sens. Pas de nouveau fit ni d’accès à la réserve dans cette synthèse ; objectif 60 % directionnels non confirmé.
