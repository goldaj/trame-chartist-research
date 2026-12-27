# Routeur de régimes : génétique, hasard et optimum exact

**Verdict : le génétique optimise mieux le problème posé, mais mieux l'optimiser ne permet pas de franchir le plafond.** L'objectif BA TRAIN d'un routeur à états fixes se décompose exactement : somme des bonnes décisions pondérées par le nombre total de cas de chaque classe. Ainsi le maximum se calcule indépendamment dans chaque état. Le code confirme cette séparation par énumération exhaustive des 4096 et 65536 routes admissibles. Aucun besoin de recherche génétique pour ce sous-problème.
Même quatre experts et huit états que le lot cross-fit précédent. 1096 OOF 2015–17 pour ajuster routeur → 730 OOF 2018–19 ; puis 1826 OOF 2015–19 → 731 MONITOR 2020/21. États suffisamment supportés 6 puis 8. Recherche GA/hasard : 96 évaluations uniques par méthode/graine et fenêtre, population initiale commune, six graines. 2304 évaluations de fitness au total (non uniques entre graines et méthodes), pas 2304 nouveaux modèles.

| Fenêtre | Méthode | BA TRAIN | BA test | Borne delta vs LAST, ou taux positif |
|---|---|---:|---:|---|
| 2018–19 | LAST | 45.669 % | 47.677 % | 0.000 pp |
| 2018–19 | GLOBAL | 52.111 % | 52.407 % | 1.124 pp |
| 2018–19 | LOCAL | 53.028 % | 51.210 % | -0.937 pp |
| 2018–19 | EXACT | 53.248 % | 51.475 % | -0.399 pp |
| 2018–19 | GA (moyenne 6) | 53.155 % | 51.337 % | 1/6 |
| 2018–19 | RANDOM (moyenne 6) | 52.575 % | 51.764 % | 3/6 |
| 2020–21 | LAST | 46.517 % | 57.362 % | 0.000 pp |
| 2020–21 | GLOBAL | 52.427 % | 52.391 % | -9.469 pp |
| 2020–21 | LOCAL | 53.523 % | 52.419 % | -9.360 pp |
| 2020–21 | EXACT | 53.847 % | 53.295 % | -8.491 pp |
| 2020–21 | GA (moyenne 6) | 53.745 % | 53.096 % | 0/6 |
| 2020–21 | RANDOM (moyenne 6) | 52.856 % | 52.295 % | 0/6 |

**Conclusion.** GA retrouve l'optimum TRAIN 2/6 puis 1/6 graines, RANDOM 0/6 aux deux fenêtres ; GA moyenne TRAIN 53,155/53,745 %, hasard52,575/52,856 %, exact53,248/53,847 %. La recherche génétique est efficace sur cette fonction de fitness mais même l'optimum exact n'est que 51,475 % en 2018–19 et 53,295 % en 2020/21 ; le simple LAST fait 57,362 % sur la seconde. En 2018–19 le hasard fait mieux que GA en moyenne malgré une fitness plus basse, et le meilleur expert GLOBAL 52,407 % bat EXACT. En 2020/21 GA53,096 % et hasard52,295 % perdent tous deux face à LAST. Le score TRAIN de la route exacte ne transporte pas son avantage. Une route calculée au maximum n'est pas forcément le meilleur modèle hors période ; accroître le budget d'évolution n'est pas ici la priorité. 
Ce résultat vaut pour l'objectif additif et des états/experts fixés, pas pour toute recherche génétique avec interactions, segmentation couplée ou contraintes de changement. Pour les futurs algorithmes évolutifs, vérifier d'abord une solution exacte, ou un témoin simple, sur le sous-problème et ne juger l'optimiseur que sur la capacité de généraliser. 

Protocole avant fit `896208d2df70ea4b6963db3306bc920b1721ddf3`. Deux sorties identiques V8 5,33 s, contrôle FNV source, split, décomposition exacte, budget, optimum exhaustif PASS. 32 bras/replays non indépendants, 2 fenêtres, 6 graines par méthode. Aucune route/poids ni prédiction individuelle publiée. Reproduction : node runner.js <CSV strictement lignes 1–3654 LF final>. TWIN 56,317% non apparié, aucun 60% confirmé, aucune réserve ni promotion, ni conseil financier.
