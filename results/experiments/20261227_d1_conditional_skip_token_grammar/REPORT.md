# Grammaire de rappel conditionnel non contigu — J+1

**Qualification réussie ; hypothèse marché non confirmée.** Un dernier signe qui commande quel symbole précédent rappeler permet bien de retrouver une syntaxe injectée. Sur 6/6 graines, la sélection chronologique ADAPT trouve exactement le couple (2,8). Elle obtient en moyenne 63,747 % sur les 731 signes synthétiques réservés, contre 57,461 % pour le meilleur lag fixe et 57,443 % pour deux rappels sans condition. Sur le générateur nul, elle revient à 50,024 %. Il ne s'agit pas d'une preuve de limite de prévisibilité du BTC, mais ce contrôle évite de confondre une méthode incapable d'apprendre la structure et une structure non identifiée dans les observations réelles. **Ce 63,75 % est synthétique, pas un backtest BTC.**

| Règle | Signal injecté (moyenne 6 graines) | Nul (moyenne 6 graines) |
|---|---:|---:|
| LAST | 49.306 % | 49.831 % |
| FIXED | 57.461 % | 50.018 % |
| ADAPT | 63.747 % | 50.024 % |
| TWO-TAP | 57.443 % | 50.417 % |
| SWAP | 49.797 % | 49.849 % |
| KNOWN | 63.747 % | 49.789 % |

### BTC/USD réel

TRAIN 2 904, validation interne 872, MONITOR 731 clôtures 2020/21. Même sélection et budget (5 choix FIXED, 25 couples ADAPT/TWO-TAP), même cible et support.

| Règle | Couple choisi | BA | Écart LAST (pp) | Borne inf. (pp) | Réparations / dégradations |
|---|---|---:|---:|---:|---:|
| LAST | 1, 1 | 57.362 % | 0.000 | 0.000 | 0 / 0 |
| FIXED | 4, 4 | 53.512 % | -3.850 | -7.065 | 108 / 116 |
| ADAPT | 1, 4 | 53.512 % | -3.850 | -7.065 | 108 / 116 |
| TWO-TAP | 2, 4 | 48.453 % | -8.909 | -13.350 | 175 / 218 |
| SWAP | 4, 1 | 57.362 % | 0.000 | 0.000 | 0 / 0 |

ADAPT choisit (1,4) et ne dépasse pas FIXED (4,4) : tous deux 53,512 % et mêmes nombres de réparations/dégradations. SWAP ne change aucune décision face à LAST à 57,362 %. Les résultats ne justifient pas de retuner les lags sur ces dates. Pour les prochaines innovations, exiger un contrôle injecté et un contrôle nul à complexité comparable avant d'attribuer une stagnation à l'apprentissage plutôt qu'au manque d'information. Même la qualification réussie ne valide pas la présence d'une structure exploitable au marché.

Protocole avant ajustement : 1b8417257674578513ee676df3ea8f5ef99439a9. Code runner.js, métriques JSON. Deux exécutions identiques, 1,92 s cumulées V8 ; contrôle FNV source, grille UTC, split et causalité PASS. 5 bras réels, 72 bras synthétiques (6 graines × 2 générateurs × 6 règles), dépendants, pas des grammaires uniques. Reproduction : node runner.js <CSV strictement lignes 1–3654 LF final>. TWIN 56,317 % repère historique non apparié. Aucun 60 % confirmé en réel, aucune réserve 2022–26 consultée ni conclusion financière.
