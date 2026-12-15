# J+1 — Décision après les essais « prédire → noter → apprendre »

**Garder la boucle comme protocole de recherche, pas la mise à jour de la grammaire comme amélioration établie.** À chaque clôture : noter la prévision émise avant le résultat, enregistrer quand la vraie réponse est disponible, puis seulement permettre son utilisation pour les prévisions suivantes. Le modèle n’a jamais à dérouler une trajectoire fictive.

1. **Gain apparent :** sur 730 jours en 2018–19, Intervalles factorisé améliore le token exact de 29,32 à 33,15 % sur une direction TWIN inchangée. Un simple compteur conditionnel d’amplitude sur 90 jours donne déjà **32,60 %** ; l’écart de +0,55 point contre ce témoin n’est pas établi (IC par mois [−2,61 ; +3,96]). Ne pas confondre ce gain avec celui du classifieur natif sur la même période, qui utilise un autre sens.
2. **Tests qui empêchent la généralisation :** changer la coupure de l’amplitude vers les terciles fait disparaître le gain clair du token exact ; pondérer les modèles selon leurs erreurs récentes ne bat pas le mélange égal. Volume signé améliore la perte d’amplitude contre le compteur sur le lot ancien, pas sur le lot récent. On a donc un signal fragile et spécifique à certaines cibles, pas un saut de performance.
3. **Réception du dernier token :** dans un stress hypothétique à une heure, retarder aussi le token de contexte atténue le gain ancien. Cette comparaison a son propre bras figé (26,58 % nominal, pas 29,32 %) ; ne pas agréger ses valeurs avec celles de la factorisation. Une heure hypothétique ne renseigne pas sur la latence effective.

**Prochain test utile :** actuellement le témoin est le compteur de 90 jours, le mélange égal vient en second. Comparer à ces deux points de repère de nouveaux signaux d’amplitude testables, puis exiger une réplication sur une période prospective préspécifiée avant de promouvoir une grammaire. Journaliser la réception dans le cadre du replay avant d’attribuer un gain à la boucle. Pour la direction, comparer toujours séparément à TWIN avec précision équilibrée ; l’objectif des 60 % n’est pas atteint par cette série d’essais. La réserve 2022–26 reste fermée. Cet audit de cinq rapports ne comporte ni nouveau fit ni nouveau score.

Rapports vérifiés :
- [twin_factorization](../20261215_d1_preq_twin_factorization/REPORT.md) (blob `c301ceb1cb748c9f95898aee413c07b3f7194cdb`)
- [base_rate_witness](../20261215_d1_preq_base_rate_witness/REPORT.md) (blob `7d90616a9881ac54d51cccaa2635616bebe8f7bd`)
- [amplitude_alphabet](../20261215_d1_preq_amplitude_alphabet/REPORT.md) (blob `4aeee7fa98befec5b22a1a46a5bbba345a78af16`)
- [amplitude_loss_mixture](../20261215_d1_preq_amplitude_loss_mixture/REPORT.md) (blob `bbf17cc1185a0f1514e848f5dd668bb7616391b8`)
- [token_receipt_stress](../20261215_d1_preq_token_receipt_stress/REPORT.md) (blob `db2d05361f8ec30fd0141633a707c20ce20f30a7`)
