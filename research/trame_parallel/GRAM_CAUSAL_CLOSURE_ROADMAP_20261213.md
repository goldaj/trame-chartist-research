# GRAM — Distinguer une bonne clôture d’une bonne prévision

Ce plan prépare **un seul** pilote H+1 avant tout fit. Il combine les constats de [lecture H1 1131–1140](../plateau_audit/reading/0071.md), [raccordement borné](../../results/experiments/20261213_gram_stack_boundary_budget/REPORT.md), [clôture asynchrone](../../results/experiments/20261213_gram_async_short_circuit/REPORT.md) et [franchissements minute](../../results/experiments/20261213_h1_antecedent_barrier_word/REPORT.md). Les deux fixtures sont des preuves locales d’encodage, pas de signal directionnel.

## Étape 1 — Une grammaire et ses jalons observables

Deux lecteurs causaux d’une fenêtre de 60 minutes qui se termine avec la garde du corpus : signes des corps 1 min, et signes de variation des clôtures 5 min. Pour chaque bloc de cinq minutes, chaque lecteur n’émet qu’à la clôture du bloc et émet un signe dans −/0/+ ou « ? » si une source requise est manquante. Les deux lecteurs sont dérivés de BTC/USD : ils ne constituent pas deux sources indépendantes. Motif du bloc : nul dès qu’une branche certifie zéro ; sinon produit signé une fois les deux signes reçus ; sinon indéterminé. Les répétitions consécutives du même motif certifié ferment une clause au deuxième bloc ; « ? » interrompt la répétition et reste distinct de zéro. Ne jamais republier des mots clos ni inclure une durée future.

## Étape 2 — Témoins qui isolent ce qui change

1. **Marges à information identique** : mêmes signes disponibles, taux de zéro, âges et masque de disponibilité, pas de clause. L’effet moyen du statut « connu » ne doit pas être porté au crédit de la syntaxe.
2. **Contrôle de disponibilité** : règle « attendre les deux lecteurs ». À disponibilité complète, les deux modes produisent le même champ produit ; l’analyse de cette strate est un contrôle négatif, pas un ajustement supplémentaire.
3. **Contrôle d’ordre** : conditions d’égalité et groupe d’émission gelés, conserver le motif courant, mais remplacer le statut de répétition par celui du même rang du dernier bloc comparable **déjà clos** dans le même groupe de disponibilité. C’est une comparaison à distribution voisine, pas une garantie d’appariement. Publier auparavant taux d’ouverture, longueurs, proportion de clauses et bascules par strate ; si la fermeture ou censure diffère de plus de 5 points sur les fenêtres ajustées, ne pas interpréter le contraste comme un pur effet d’ordre.

## Étape 3 — Passage au marché autorisé seulement après garde

Vérifier sur les 43 800 origines alignées avec CUT : (a) horloge M1/5 min et état manquant qualifiés ; (b) expliquer le taux d’état indéterminé par source ; (c) tester sur fixtures qu’un zéro reçu ne valide pas les signes bruts manquants et que les préfixes ne changent pas en ajoutant des observations futures. Une image agrégée n’est pas preuve de reçu historique ; aucun test de latence marché sans horodatage qualifié. Les absences naturelles et celles injectées pour ce contrôle doivent être rapportées séparément. Si aucun trou naturel utile n’est détecté, le contraste de disponibilité reste un test de robustesse et n’entre pas dans la sélection de modèle.

Si (a–c) passent, comparer en pré-2022, mêmes plis et seuil, une fois seulement : CUT, marges, grammaire réelle, témoin d’ordre **sur le même support**. Rapport : taux de clauses et fragments ouverts, budget de modifications, corrections/dégradations par classe, BA, Brier et IC mensuel apparié. Publier indépendamment si une clause est reconnaissable sans prouver sa valeur directionnelle. Abandonner l’attribution si un effet vs CUT n’existe pas face aux marges. La réserve reste fermée et l’objectif de 60 % aux deux horizons ne change pas.

**Statut** : protocole de conception, aucun ajustement ni score supplémentaire. Le lot H+1 est à déclencher par son volet ; J+1 doit être une réplication distincte à définition fixe, pas un élargissement immédiat sur des origines qui se recouvrent.
