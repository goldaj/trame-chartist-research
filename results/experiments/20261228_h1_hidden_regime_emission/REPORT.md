# Régimes cachés et émissions — transfert H+1
Protocole 7f18fade6cea8c124e6040feb8fcf3b29c489380. 544 comparaisons forward exhaustives, normalisation et mutation future vérifiées ; 8749 TRAIN, deux DEV 1453 heures, 7 ajustements et 14 évaluations. Reset du filtre entre segments non contigus et dix émissions d'amorçage disponibles avant première prédiction. Paramètres gelés après 30 étapes TRAIN ; filtration seulement après chaque vraie clôture.
| Bras | Août–sept. BA | Nov.–déc. BA | Changements vs LAST | Bornes delta vs LAST (pp) |
|---|---:|---:|---:|---:|
| LAST | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| IID | 50,000 % | 50,000 % | 750 / 733 | -7,073 / -9,230 |
| OBS-JOINT | 54,907 % | 57,060 % | 0 / 0 | 0,000 / 0,000 |
| HMM-SIGN-A | 48,918 % | 49,503 % | 706 / 723 | -8,142 / -9,695 |
| HMM-SIGN-B | 45,093 % | 42,940 % | 1453 / 1453 | -14,147 / -18,460 |
| HMM-JOINT-A | 45,973 % | 50,187 % | 695 / 735 | -11,555 / -9,547 |
| HMM-JOINT-B | 45,915 % | 50,187 % | 696 / 735 | -11,586 / -9,547 |

**Conclusion.** OBS-JOINT reproduit exactement LAST dans les deux DEV ; le champ amplitude améliore légèrement NLL en seconde fenêtre (0,681841 contre 0,683297) sans changer une direction. HMM-SIGN-A48,918/49,503 % perd 108/117 prévisions nettes, HMM-SIGN-B45,093/42,940 inverse toutes les 1453 décisions de LAST dans chaque fenêtre, comme dans le lot J+1 récent. Les NLL d'émission TRAIN des deux initialisations signe sont 0,693134 et 0,693268, proches de log(2) ; une petite différence de vraisemblance ne démontre aucun classement directionnel. JOINT-A/B restent aussi inférieurs à LAST. Deux états et deux initialisations ne permettent pas de conclure sur toute la famille HMM. Aucun 60 % confirmé, aucun retuning.
 
Agrégats par classe, loss TRAIN d'émission et NLL directionnelle dans metrics.json. Reproduire `python run.py <dir2018H1> <dir2018Q3> <dir2018Q4> <dir2019>` avec fichiers JSON natifs nommés YYYY-MM.json et SHA-256 du code. Recherche personnelle historique uniquement, aucune donnée brute, décision individuelle, seuil d'amplitude ou poids publiés ; CUT gelé non apparié, réserve fermée.
