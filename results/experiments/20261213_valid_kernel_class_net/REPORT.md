# VALID · La baisse du score des noyaux vient surtout des non-hausses

[Protocole avant analyse](PROTOCOL.md) · [Calcul](check.mjs), `node check.mjs`. À partir des [agrégats KERNELCHOIR](../20261208_s3r_d1_kernelchoir/metrics.json) et des [effectifs communs](../20261208_s3r_d1_flipfirst/metrics.json), sans rouvrir les prévisions. Le couple entier de soldes non-hausse / hausse est unique pour chaque bras : sa somme doit être le net global et sa moyenne pondérée par `1/(2*N_classe)` doit donner le delta de BA. Le code confirme ces identités à 1e−12.

| Bras | Net non-hausses | Net hausses | Δ rappel non-hausses (pts) | Δ rappel hausses (pts) |
|---|---:|---:|---:|---:|
| 8 noyaux | −32 | +8 | −3,80 | +0,81 |
| 32 noyaux | −43 | +17 | −5,10 | +1,73 |
| 128 noyaux | −51 | +1 | −6,05 | +0,10 |
| Marges seules | −13 | −3 | −1,54 | −0,31 |
| Permutation 32 | −47 | −12 | −5,58 | −1,22 |

Les noyaux ne dégradent donc pas uniformément les deux classes. Avec 32, le rappel progresse ponctuellement côté hausse et recule presque trois fois plus côté non-hausse. Avec 128, il ne reste pratiquement rien du gain côté hausse. Le contraste non permuté à 32 se distingue surtout sur la classe hausse, mais ne bat pas le repère au total. Ces soldes n'identifient pas individuellement corrections et dégradations par classe, ni un biais de seuil causal, ni une amélioration robuste du rappel haussier. Un essai diagnostique doit garder le seuil et tester séparément ajout de correction et choix du sens, sans optimiser après coup. Pas de nouvel ajustement, réserve fermée.