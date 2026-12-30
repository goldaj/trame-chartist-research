# J+1 : phase décimale du prix et traversée de niveaux arrondis

**Résultat négatif.** La phase de la clôture autour de niveaux arrondis USD et la traversée de ces niveaux ne dépassent pas les témoins causaux. Le déplacement de la grille des seuils peut même améliorer le score nominal, ce qui contredit l'attribution automatique à un seuil décimal psychologique.

[Protocole préalable](PROTOCOL.md) · [Code](run.js) · [Agrégats](results.json) · [Parent](../20261230_d1_extreme_pair_lag/REPORT.md). Préenregistrement `84ecc6735239eb3952ec24661fabb48d7aa36916`. 12/12 BA LAST/COUNT8 identiques au parent ; 5 025 fixtures entières, 116 préfixes, deux exécutions V8 identiques (10676/10612 ms, FNV64 `70f7bc9937b144a1`). 60 nouveaux objets dont témoins, 72 évaluations/rejeux.

| Bras (2020–21) | BA % | Borne gain LAST (pt) | Borne gain COUNT (pt) | Soutien TRAIN /731 | Plafond double soutien % |
|---|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — |
| COUNT8 | 52,992 | — | — | — | — |
| PHASE | 54,457 | -6,115 | -2,495 | 731 | 57,362 |
| PHASE-HALF | 54,457 | -6,115 | -2,495 | 731 | 57,362 |
| PHASE-QUARTER | 54,457 | -6,115 | -2,495 | 731 | 57,362 |
| PHASE-X3 | 52,471 | -8,410 | -4,302 | 731 | 57,741 |
| EXACT-NEAR | 51,450 | -9,289 | -5,075 | 731 | 57,362 |
| CROSS | 51,402 | -10,891 | -5,874 | 731 | 57,362 |
| CROSS-HALF | 55,569 | -4,386 | -0,228 | 731 | 57,362 |
| CROSS-X3 | 54,959 | -5,588 | -1,071 | 731 | 57,362 |
| LEADING | 50,097 | -12,329 | -7,293 | 731 | 57,441 |
| PHASE-LAG7 | 52,183 | -9,028 | -4,585 | 731 | 57,362 |

- PHASE et ses décalages d'un demi et d'un quart de cellule sont exactement les mêmes décisions sur les six fenêtres, malgré 731/731 codes différents sous demi-phase en 2020–21. C'est une permutation des cellules, pas trois stratégies.
- CROSS 51,402 %, 104 réparations/145 dégradations, borne −10,891 pt vs LAST. Le décalage d'un demi-pas modifie les codes de traversée 185/731 ; CROSS-HALF atteint 55,569 % et le dépasse de 4,167 pt (borne +1,183), mais ne dépasse ni LAST ni COUNT à borne positive. Ses 67 réparations sont toutes classe1, ses 68 dommages tous classe0. La différence dépend de la convention.
- CROSS 2018 56,465 % (27R classe0,23D classe1), borne +2,161 vs COUNT et +0,781 vs CROSS-HALF, mais −2,042 vs LAST. Aucune confirmation en 2020–21. Trois bornes positives LAST concernent 2015 seulement (PHASE-X3, EXACT-NEAR, CROSS-X3) ; aucune simultanément COUNT. 0/60 BA >=60 %.
- Tous les bras ont soutien TRAIN complet en 2020–21. Huit objets ont plafond double soutien égal à LAST (PHASE, HALF, QUARTER, EXACT-NEAR, CROSS, CROSS-HALF, CROSS-X3 et PHASE-LAG7). Maximum récent PHASE-X3 57,741 %. Maximum toutes fenêtres 58,152 % PHASE/alias en 2015, non prédictif. Aucun gain caché par la seule rareté des cellules.

Aucune conclusion sur la réalité des ordres au carnet, profondeur, intrabougie ou rentabilité. L'unité ×3 est un placebo, pas un taux de change. Réserve fermée ; ne pas retuner les seuils.
