# GRAM — fermer un fragment dès que son retour devient impossible

Le retour centré exige somme et moment temporel nuls. Sur une fenêtre de 12 positions, son impossibilité peut être décidée à partir du préfixe et du nombre de places restantes, sans connaître les vrais prochains signes. On mémorise les états des continuations hypothétiques (4 106 états), et un token de repli pourrait être émis dès qu'il ne reste aucune continuation valable.

Sur **488 873 mots qui ne ferment pas**, **406 134 (83,08 %)** sont reconnus comme impossibles avant ou à la 8e position, contre **25 434 (5,20 %)** si on ignore le moment. Le contrôle exact du retour ordinaire et le budget naïf coïncident sur ces mots. La première impossibilité centrée est observée en position 4 contre 7 pour le témoin. Aucune des **42 568** clôtures possibles n'est rejetée. Les 246 220 mots non rejetés par le témoin à l'échéance sont des clôtures valides sous sa règle plus simple, pas des erreurs de son test de viabilité.

Ce résultat qualifie un **signal causal de repli**, pas le BTC. Pour le tester sur les bougies, comparer le prochain mouvement à un témoin qui émet à des âges similaires et figer l'échéance avant essai. Ne pas traiter une continuation possible comme probable. Deux exécutions identiques ; `node research/trame_parallel/gram_centered_dead.js`.
