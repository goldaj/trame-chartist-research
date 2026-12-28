# Dominance des rangs d'amplitude par signe J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/11b3ca4cc88af1a94ee05c94d9e8661ab981431b/results/experiments/20261228_d1_signed_magnitude_rank_grammar/PROTOCOL.md). 54 évaluations, 15 625 fixtures. 7 642 fixtures PAIR ≠ NET, 2 760 PAIR ≠ MED et 7 336 PAIR ≠ ROT. PAIR compare les modules de chaque hausse avec ceux de chaque baisse, non la somme du chemin. Rotation affecte les modules aux autres signes indépendamment de leur ordre, sans changer les signes, les modules disponibles ou la fenêtre. Inversion, permutation et échelle vérifiées. Les cas sans comparaison sont comptés mais aucun sur ces six fenêtres.

| DEV | LAST | COUNT | NET | MAX | MED | PAIR | JOINT | ROT | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 46,981 | 49,573 | 50,523 | 47,978 | 48,248 | 46,200 | 49,306 | 49,406 |
| 2016 | 53,068 | 51,712 | 49,771 | 51,374 | 48,993 | 52,198 | 54,661 | 48,544 | 48,947 |
| 2017 | 46,597 | 54,973 | 56,677 | 50,304 | 51,594 | 52,928 | 54,065 | 46,816 | 49,798 |
| 2018 | 44,368 | 45,639 | 47,147 | 48,686 | 52,949 | 49,671 | 49,133 | 50,969 | 53,160 |
| 2019 | 51,005 | 55,065 | 52,386 | 51,259 | 48,014 | 48,962 | 51,521 | 52,954 | 51,488 |
| 2020–21 | 57,362 | 50,203 | 53,800 | 49,309 | 53,733 | 51,986 | 50,550 | 54,735 | 47,618 |

BA en %. 2020/21 PAIR 51,986 vs LAST 57,362, 0+109 réparations et 127+0 dégradations (−18 correctes nettes), borne descriptive -8,476 pp. 205/731 tokens différents de NET, 100/731 de MED, 453/731 de ROT, 110/731 de LAG. La dominance est distincte du signe net mais ne conduit pas à une prévision supérieure ; ROT lui-même est supérieur à PAIR sur la période récente. JOINT 50,550.

En 2017 PAIR 52,928 vs LAST 46,597, borne +1,784 pp, mais NET 56,677 supérieur. En 2018 l'amorce t18 inverse de nouveau l'orientation LAST du corpus limité t10 (44,368 au lieu de 55,632), conformément au diagnostic de suppression TRAIN ; les témoins MED, LAG et ROT sont au-dessus de PAIR. Ne pas attribuer une amélioration contre un témoin fragilisé à un gain robuste. Pas de transport récent.

Reproduction : `node run.js <CSV borné lignes 1–3654>` (ou appeler run avec son contenu). JavaScript V8 monothread, FNV1a64 8bc16902c74ab2e0; 9,7 s observées. Générateur xorshift, graines et fenêtres dans le code. Données Bitstamp D1 déjà épinglées SHA Git a8f2da91cb00fce75117ba5bf000384f240abd56; uniquement 2012–2021. Contrôles comparables à même support; aucune preuve d'indépendance des dates ni de première réception réelle. Agrégats uniquement. Aucun score confirmé à 60 %, aucun retuning ni réserve ouverte. TWIN gelé non apparié.
