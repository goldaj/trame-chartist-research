# VALID : sélectionner quelques voix fiables ne suffit pas

Sélecteur libre à **chaque origine**. Admission reconstruite à 257/234 branches natives ; après déduplication et suppression des opposés sur **TRAIN 2017–18**, restent 235/209 experts hors CUT/TWIN. Évaluation commune : 26 279 heures / 1 095 jours de MONITOR 2019–21. Aucun choix de cadence, poids ou seuil sur MONITOR.

| Précision équilibrée | H+1 | J+1 |
|---|---:|---:|
| CUT/TWIN | 55,964 % | 55,062 % |
| Majorité | 55,945 % | 54,281 % |
| Fraction des dissidents + côté du repère (L2) | 55,932 % | 55,062 % |
| Voix individuelles (L1) | 55,736 % | 55,062 % |
| Voix individuelles (L2) | 55,733 % | **46,970 %** |

L1 retient **56/4 poids d’experts**. H+1 : 414 réparations pour 480 dommages (IC95 % du différentiel **[−0,510 ; +0,045] points**). J+1 : malgré quatre poids, il ne change aucune décision ; son Brier sur désaccord se dégrade face à la fraction seule. Le routeur dense change 387 décisions à J+1, 151 réparations contre 236 dommages (IC95 % **[−11,148 ; −4,821] points**). La souplesse de commuter et l'abondance de voix ne révèlent pas quand les dissidents ont raison. Donner plus de poids à cette même famille de sorties n'a pas franchi le plafond.

Reconstruction avec `admit.py RACINE REGISTRE.json SEUILS_MANUELS.json CARTE_SORTIE.json` et les modules [implementation_link](../20261214_valid_oracle_implementation_link/implementation_link.py) et [static_threshold_wiring](../20261214_valid_oracle_static_threshold_wiring/static_threshold_wiring.py) sur PYTHONPATH ; la carte est épinglée et vérifiée dans `replay.py RACINE REGISTRE.json CARTE_SORTIE.json`. Deux exécutions cohérentes après choix de la syntaxe scikit-learn récente (L1/L2 inchangé). Réserve 2022–26 fermée ; seuls les agrégats sont publiés.
