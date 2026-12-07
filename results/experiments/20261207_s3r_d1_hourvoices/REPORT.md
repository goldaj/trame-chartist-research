# D1-352 · HOURVOICES : le désaccord des modèles horaires comme grammaire du jour

Au lieu de découper une courbe de prix directement, le cycle découpe les 24 prévisions horaires déjà émises à l’origine du jour, selon que plus de 10 % des 41 candidats s’opposent à CUT. La plus récente est émise deux heures avant l’origine ; les résultats horaires réalisés ne servent pas à construire le contexte. Les empreintes du pool H1-420 sont inchangées. Les heures de divergence représentent **4,46 %** du temps sur les jours ajustables, environ **1,93 changement** d’état par jour contre **1,94** en permutant les heures complètes, avec dernier point et marges préservés.

| Bras (1 826 jours) | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Marges horaires seules | 54,970 % | 0,247773 |
| Grammaire des désaccords, heures permutées | 54,216 % | 0,247726 |
| Grammaire des désaccords, ordre réel | 54,394 % | 0,247541 |

Le vrai découpage fait **−0,127 point** contre TWIN (IC [−1,387 ; +1,295]) et **+0,178 point** contre la permutation (IC [−0,738 ; +1,129]). L’agrégation simple bat nominalement TWIN de **0,449 point**, mais sur seulement **28 décisions changées**, un Brier un peu moins bon et un pool choisi rétrospectivement. Ce point n’est pas un gain confirmé et n’invite pas à régler le seuil de divergence sur le même lot.

Couverture commune de 1 822 jours, repli TWIN ailleurs. [Code](../../../research/token_grammar/hourvoices_d1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Fixtures : alignement émission/cible et trous ; causalité par construction puis deux relectures identiques. Réserve fermée.