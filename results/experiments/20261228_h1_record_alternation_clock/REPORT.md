# Transfert H+1 de l'horloge de records alternés

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/08a3244d42bda50a3b32638a59d0399b06ce6d0a/results/experiments/20261228_h1_record_alternation_clock/PROTOCOL.md). 20 évaluations, 32 805 fixtures de modes, 262 440 contrôles préfixe/réflexion, 1 577 durées décalées exactes. 16 archives natives SHA conformes, prix exacts à 10⁻⁸, 8 740 TRAIN et deux fenêtres DEV de 1 444 heures ; reset aux trous et aucune réserve.

| Fenêtre | LAST | TWO-SWITCH | ONE-SWITCH | UNIT-CLOCK | FIX4 | CLOCK-LAG | TOKEN-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 55.058 % | 55.171 % | 54.728 % | 54.795 % | 55.084 % | 54.944 % | 54.805 % |
| 2019NovDec | 56.932 % | 57.211 % | 56.806 % | 56.938 % | 56.285 % | 56.964 % | 57.231 % |

La double alternance déclenche 42/40 fois sur 196/196 clôtures contre 157/164 sur 257/267 en changement unique et 11/11 sur 181/182 pour l'horloge des signes. Tokens distincts du changement unique sur 979/1 058 origines, de l'unitaire sur 636/733, du décalage d'une unité sur 438/509. TWO-SWITCH améliore LAST ponctuellement de +2/+4 bonnes décisions nettes (14R/12H puis 23R/19H), mais bornes −0,416/−0,471 point. Face à FIX4, +1/+13 correctes nettes, bornes −0,762/−0,147. Face au contrôle de durée exacte CLOCK-LAG, +4/+4 nettes, bornes −0,452/−0,485. AGE et EMIT exactement LAST sur les deux fenêtres ; TOKEN-LAG meilleur point brut dans la seconde. La direction du petit écart est stable pour TWO-SWITCH mais l'incertitude et le témoin retardé empêchent toute attribution de gain. Cible et horizon inchangés. [Agrégats](metrics.json), aucune promotion.
