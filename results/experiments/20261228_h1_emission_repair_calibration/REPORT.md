# H+1 · calibrer la réparation, pas le type d'événement

**Le potentiel de réparation est même plus large que l'oracle des émissions, mais la calibration causale n'en récupère pas une part fiable.** [Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/1c01a8eb4a34b9db185635405fb6f44c54594d73/results/experiments/20261228_h1_emission_repair_calibration/PROTOCOL.md), [correction de sérialisation](IMPLEMENTATION_NOTE.md), [code](run.py), [agrégats](metrics.json). 16 SHA, 3 124 fixtures, deux sorties identiques SHA256 1ee5ad991d39e20bde99c30011efc524395ebfcd09788580967eb3714e40c990. 4 311 TRAIN A, 4 416 CAL, 1 431+1 431 DEV (garde d'une heure supplémentaire vs précédent lot pour le descripteur retardé), 987 possibilités de bascule en CAL. Les deux LAST ont exactement les mêmes directions sur les deux fenêtres. 18 évaluations causales, quatre oracles distincts.

| Bras | Août–sept. | Nov.–déc. | Δ réponses nettes vs LAST A |
|---|---:|---:|---:|
| LAST-A | 55,087 | 56,891 | 0 / 0 |
| LAST-FULL | 55,087 | 56,891 | 0 / 0 |
| TOP1 | 55,154 | 57,173 | 1 / 4 |
| EXCLUSIVE | 51,632 | 52,740 | -49 / -59 |
| GATE-SIGN | 55,087 | 56,891 | 0 / 0 |
| GATE-MASS | 53,659 | 55,003 | -20 / -27 |
| GATE-TYPE | 54,393 | 56,784 | -8 / -1 |
| GATE-JOINT | 54,068 | 56,464 | -14 / -6 |
| GATE-LAG | 54,051 | 57,447 | -15 / 8 |
| ORACLE-CANDIDATE | 64,387 | 67,434 | 133 / 151 |
| ORACLE-E | 59,393 | 60,879 | 62 / 57 |

Les 987 opportunités CAL produisent 0/2, 2/6, 1/4, 3/12, 3/14 cellules autorisées (signe, masse, type, joint, retard), toutes les cellules observées atteignant 10 cas. Le signe seul bloque toutes les bascules. GATE-MASS −20/−27 nettes, GATE-TYPE −8/−1, GATE-JOINT −14/−6. Même les cellules au-dessus du seuil en CAL ne conservent pas le bénéfice attendu. Le témoin à descripteur retardé gagne +8 sur le second lot mais −15 sur le premier, borne seconde −0,134 pp. TOP1 +1/+4 réponses, borne seconde +0,070 pp, pas de transfert et aucune preuve que les cellules calibrées l'améliorent.

**Diagnostic importante distinction** : la proposition de forcer un type E exclusif crée 315/361 occasions de modifier LAST. En connaissant uniquement la future justesse de la proposition, on pourrait réparer 133/151 erreurs, 0 dégradation ; oracle candidat 64,387 / 67,434 %, contre 59,393 / 60,879 % lorsque l'on connaît E réel. Le candidat peut donc tomber juste sur Y sans bien prédire E. Le grand oracle ne démontre pas qu'un détecteur causal existe ; il borne seulement la capacité de ce menu. Le test doit maintenant privilégier les informations qui discriminent les 133 contre 182 et 151 contre 210 bascules correctes/erronées, et non le seul taux global de classification E. Ne pas assouplir les seuils sur ce DEV. Aucun 60 % réel, aucune promotion.
