# D1-200 — COVERAGE : l'accord entre variantes ne couvre pas assez d'erreurs

Audit des neuf bras principaux des cycles 188–199 qui ont produit des prévisions. Les neuf suites de décisions sont distinctes et toutes comparées à TWIN (54,52 %, 836 erreurs sur 1 826 dates). Le plafond ci-dessous suppose qu'on connaît déjà la réponse et ne casse aucune bonne prédiction ; **ce n'est pas un backtest de modèle**.

| Nombre de désaccords requis | Jours touchés | Erreurs TWIN touchées | Plafond théorique |
|---|---:|---:|---:|
| ≥1 | 817 | 356 | 73,90 % |
| ≥2 | 418 | 187 | 64,74 % |
| ≥3 | 178 | 76 | 58,69 % |
| ≥5 | 20 | 9 | 55,03 % |

Un vote d'au moins cinq variantes donne en réalité **54,41 %** (9 erreurs corrigées et 11 bonnes réponses perdues). Même un sélecteur connaissant les réponses n'atteindrait pas 70 % s'il se limitait aux cas de désaccord multiple. En autorisant un seul désaccord, viser 70 % demanderait d'identifier 79,9 % du poids des erreurs accessibles sans toucher une bonne réponse. PATCHWORK, pourtant à 50,13 %, atteint 70 erreurs qu'aucun autre bras de ce groupe n'atteint. Cela montre la complémentarité possible d'un signal faible, pas une justification de le retenir comme prédicteur.

Vérification hashes et alignement exact avec TWIN, fixture et double calcul identique. Aucun modèle, donnée réservée ou ordre. Cette borne porte sur cet ensemble seulement et ne borne pas les recherches futures. Protocole `b396efb6cb960fd3ce9c31e1618c7d1bab4cb361`. Code `research/s3r_d1/coverage_d1_200.py`, commande `python -m research.s3r_d1.coverage_d1_200 --out daily200`. [Métriques](metrics.json).
