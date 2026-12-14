# J+1 — le gagnant d'un duel de codeurs n'améliore pas le modèle prix

Fit sur **364 jours en 2016**, puis test apparié sur **727 jours** 2020–21. Tous les descripteurs arrêtés à t−1h, labels contrôlés exactement et trois fixtures de clôture UTC passées. Contrairement au [vote direct](../20261214_d1_coder_clock_vote/REPORT.md), les fractions ne fixent pas un sens : elles décrivent un régime.

| Entrée de la même tête logistique | Précision équilibrée | Brier | Changements vs prix seul |
|---|---:|---:|---:|
| Prix seul | **56,541 %** | 0,251008 | 0 |
| Prix + fractions à première frontière | 55,564 % | 0,253096 | 68 |
| Prix + fractions du solde terminal | 53,551 % | 0,253538 | 90 |
| TWIN apparié | **56,487 %** | — | — |

L'écart prix seul–TWIN de +0,055 point est incertain ([−4,159 ; +4,735] points). Ajouter la première frontière coûte **0,978 point** face au prix seul (IC descriptif [−3,098 ; +1,178]), le solde terminal coûte 2,990 points. Le découpage est moins mauvais que le comptage terminal, sans valeur ajoutée sur le témoin prix. Pas de nouveau seuil, pas de réentraînement à MONITOR.

Le premier exécutable a chargé en plus les anciennes tables 2013–15 sans les utiliser ; le lecteur a été borné aux seuls trois fichiers prévus et le calcul rejoué. Aucun accès aux années réservées. Reproduction : `python d1_coder_clock_as_descriptor.py` depuis la racine des sorties gelées ; aucune valeur individuelle publiée.
