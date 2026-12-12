# D1 : trois candidats reconstruits sans voir la cible de leur pli

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). **1 826 / 1 826 dates** ; 61 plis par mois d’origine (dont mois de bord), 183 petits modèles, 1 754 à 3 580 observations d'entraînement selon pli. Les 182 premières origines, les maxima d’apprentissage et les empreintes des modèles correspondants sont inchangés quand on tronque toutes les données après le premier semestre. Précontrôle D1 et purge 20 jours vérifiés. Les timestamps sont ceux de la simulation historique, pas des attestations d’émission réellement observée.

| Bras | Précision équilibrée | Réparations / dégradations |
|---|---:|---:|
| TWIN | 54,521 % | — |
| Blocs signés 6 h | 53,613 % | 30 / 48 |
| Excursions héritées | 53,537 % | 12 / 30 |
| Huit blocs amplitude/rendement | 53,131 % | 48 / 73 |
| Vote 2/3 | 53,647 % | — |

**Limite du pool.** 69 erreurs de TWIN réparables au total et 112 bonnes réponses susceptibles d’être abîmées. Plafond sans aucune dégradation **58,309 %**, pas un score de prévision. Il manque au moins 29 corrections nettes inédites au cas le plus favorable. **Aucun routeur n’a été ajusté.** Ce petit pool qualifie la méthode de reconstruction ; pour viser 60 %, augmenter en priorité la diversité des sources et des erreurs couvertes, pas la complexité d’un routeur sur ces seules trois recettes.

Le format privé contient dates de pli, dernière cible train, dernière feature et scores ; l’heure de résolution en archive est conventionnellement la clôture, protégée par la purge, non une mesure de latence. Pour rejouer, copier les `check.py` des pilotes amplitudes et excursions en `amp.py` et `lane.py` (SHA contrôlées) et tourner sur un fil CPU. Pas de cas individuel publié, aucune réserve.
