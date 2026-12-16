# VALID · Le vote à trois experts manque d’occasions, même parfaitement choisi en 2021

| Année | TWIN | Majorité | Arbitre rétrospectif TWIN ou majorité | Corrections accessibles |
|---|---:|---:|---:|---:|
| 2020 | 56,65 % | 62,68 % | 66,42 % | 34 |
| 2021 | 55,70 % | 52,07 % | **57,06 %** | **5** |

Sur le même lot que le [diagnostic des désaccords](../20261216_valid_j1_majority_shift_decompose/REPORT.md), l’arbitre connaît la vérité et ne choisit la majorité que quand elle corrige réellement TWIN. Chaque correction vaut 50 divisé par l’effectif de sa vraie classe, en points de précision équilibrée. Les scores du vote reconstruits à partir des deux sources retombent sur les 62,68 % et 52,07 % publiés, ce qui vérifie la cohérence agrégée, pas l’identité de chaque ligne.

En 2020, **11 bascules parfaites au minimum** pouvaient suffire. En 2021, même après avoir pris les cinq possibles, il manque **2,938 points**, soit **au moins 11 corrections nettes supplémentaires sur des erreurs que ce menu ne sait pas corriger** (11 suffisent arithmétiquement quel que soit leur mélange de vraies classes, à zéro nouvelle erreur). Même un meilleur routeur ne peut pas les créer à l’intérieur de ce menu. Il faut donc exiger d’un nouvel expert qu’il ouvre assez de corrections non redondantes avant d’optimiser son routeur. Cette borne ne limite pas le menu étendu et n’est ni une précision prévisible, ni une validation statistique à 60 %.

Sources d’entrée : blobs Git `c220af870f3317aac080f6f891cf871784f0795d` et `7202cd08a93151ca2e96d687d83923eb29325e3b` du diagnostic et du [témoin Wick](../20261216_d1_wick_effort_clock/results.json). [Calcul](check.js) · [Résultats](results.json) · [Protocole](PROTOCOL.md). Aucun fit ni réserve ouverte.
