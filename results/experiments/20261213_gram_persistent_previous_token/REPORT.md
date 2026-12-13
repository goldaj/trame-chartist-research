# GRAM · Une vraie mémoire entre tokens, au-delà d'une fenêtre

Sur **4 096 mots distincts** et **45 056 coupures techniques**, conserver l'état complet reproduit toujours la lecture intégrale, sans réémettre ni modifier rétroactivement les tokens passés. Oublier seulement le préfixe incomplet modifie la suite de tokens dans **28 504 cas (63,3 %)**. Garder la règle du token en cours mais oublier l'influence du dernier signe sur la règle **suivante** altère **18 176 cas (40,3 %)**. Tout oublier change **35 448 cas (78,7 %)**. Des fins peuvent coïncider malgré une règle ou un début différent ; compter seulement les fins déclencherait de faux accords.

C'est une première fixture pour séparer réinitialisation de calcul et mémoire réellement transmise, répondant à la limite du précédent [lexique M1](../20261211_s3r_exotic_m1_adaptive_prefix_lexicon/REPORT.md). Les mots sont synthétiques uniformément énumérés : aucun de ces pourcentages n'est une fréquence de marché ni une performance de prédiction. S'il est testé ensuite sur BTC, comparer les politiques sur la même grille, introduire un warm-up causal et des contrôles à durée appariée, puis vérifier que les bons changements se généralisent entre périodes.

[Protocole](PROTOCOL.md) · [Code](replay.cjs) · [Métriques](metrics.json). Deux replays identiques, aucune cible ou réserve lue.
