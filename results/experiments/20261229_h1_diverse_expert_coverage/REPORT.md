# H+1 — Transfert des huit experts hétérogènes

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Deux replays strictement identiques, 16 SHA, 376 contrôles de préfixe et alphabet sur toutes les origines. 4323 TRAIN base / 4416 TRAIN routeur ; 2 × 1 443 DEV, 12 bras = 24 évaluations. Pas de changement de cible, pas de réserve.

| Bras | Août–sept. 2019 BA % | Nov.–déc. 2019 BA % |
|---|---:|---:|
| LAST | 55,099 | 56,902 |
| COUNT8 | 55,381 | 56,764 |
| CLOSELOCATION | 55,099 | 56,902 |
| GAPBODY | 54,404 | 56,772 |
| RANGEVOL | 55,099 | 56,902 |
| TREND20 | 55,099 | 56,902 |
| VOLUMESHIFT | 55,099 | 56,902 |
| WEEKDAY | 50,681 | 49,510 |
| VOTE | 55,099 | 56,902 |
| MEAN | 55,099 | 56,902 |
| VOTE-CAL | 54,707 | 56,648 |
| SIGNATURE | 54,775 | 56,687 |
 
En H1, CLOSELOCATION, RANGEVOL, TREND20, VOLUMESHIFT, VOTE et MEAN donnent exactement LAST sur les deux fenêtres (0 bascule). Le pool de huit signatures n'occupe que 12 signatures en TRAIN et 11 dans chaque DEV, aucune origine inédite ; le problème est non la taille de l'alphabet mais la convergence des décisions. GAPBODY produit 37R/52H et 44R/44H face à COUNT8, bornes −1,942 et −0,903 pp. SIGNATURE 54,775 % et 56,687 %, négatif face à LAST ou COUNT8. 

**Oracle** (signe connu a posteriori) : 79,185 % et 79,877 %. Les meilleures paires incluent WEEKDAY, seul proche du hasard à 50,681/49,510 %, dont les désaccords ajoutent une possibilité de réparation, pas un choix causal : COUNT8/WEEKDAY 77,869 % (717 désaccords), GAPBODY/WEEKDAY 78,219 % (724). Ne pas assimiler cette diversité à un gain prévisible. J1 montre forte diversité et manque de couverture des signatures ; H1 montre ici l'inverse, faible diversité et couverture complète.

Décision : aucun routeur robuste sur le même support. Ne pas retuner les mêmes variables pour le monitor ; privilégier un modèle causal de réparation avec témoins appariés et contrôles négatifs. Aucune promotion, réserve 2022–26 fermée.
