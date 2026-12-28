# Régimes cachés cycliques à trois états — H+1
Protocole 3b786335ebd0f3c5613a75df94d7aaa06e2d17ba. 48 comparaisons forward exhaustives, normalisation et mutations futures vérifiées ; 8749 TRAIN, deux DEV 1453 heures, 6 bras /12 évaluations. Fit EM restreint à transition cyclique + reset uniforme, aucune sélection d'initialisation, filtration après clôture réelle. 
 
| Bras | Août–sept. BA | Nov.–déc. BA | Changements vs LAST | Bornes delta vs LAST (pp) |
|---|---:|---:|---:|---:|
| LAST | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| OBS2 | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| IID | 50,000 % | 50,000 % | 750 / 733 | -7,073 / -9,230 |
| CYCLE-A | 53,751 % | 55,634 % | 201 / 221 | -2,702 / -3,088 |
| CYCLE-B | 53,689 % | 55,775 % | 293 / 315 | -3,621 / -2,951 |
| CYCLE-MOM | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |

**Conclusion.** CYCLE-A53,751/55,634 % vs LAST54,907/57,060 %, −23 nettes chacune. CYCLE-B53,689/55,775 % perd 13/17 nettes. Les deux modèles 3 états dépassent descriptivement les deux variantes HMM2 signe de l'expérience précédente, mais restent sous LAST. NLL d'émission TRAIN0,685381/0,687829 vs HMM2 signe0,693134/0,693268 ; vraisemblance plus élevée à capacité différente, pas un test de gain de direction.
 
CYCLE-MOM est non faisable pour les émissions symétriques préfixées ; fallback LAST comme prévu. Le motif de signes TRAIN (-,-,-) ne satisfait pas tous les moments de la construction cyclique. OBS2 à mémoire observée reproduit exactement LAST dans les deux DEV malgré NLL légèrement meilleure. Le gain théorique de capacité ne se traduit donc pas en prédiction confirmée dans cette expérience. Ce n'est pas une réfutation des HMM3 en général. Pas de 60 %, aucun retuning.
 
Agrégats par classe, loss TRAIN d'émission et NLL directionnelle dans metrics.json. Reproduire `python run.py <dir2018H1> <dir2018Q3> <dir2018Q4> <dir2019>` avec fichiers JSON natifs SHA-256 épinglés. Recherche personnelle historique uniquement, aucune donnée brute, décision individuelle, seuil d'amplitude ou poids ajustés publiés ; CUT gelé non apparié, réserve fermée.
