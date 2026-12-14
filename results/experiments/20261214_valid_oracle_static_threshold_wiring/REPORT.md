# VALID — seuil de décision identifié pour 491 branches sur 518

Ce cycle ne consulte ni prix, ni prévisions, ni cibles : il rapproche ce que le script évalue de ce qu’il sauvegarde. Lorsque l’agrégat transmet exactement le même argument de seuil et exactement le même dictionnaire de votes que l’export, le seuil est classé `prior`. Le code des deux helpers et de leur fonction de comparaison est épinglé ; la comparaison est strictement supérieure.

| Horizon | Registre | Reconnues par le code statique | Déjà manuelles parmi ces reconnues | Total vérifié, manuel + statique | Restant |
|---|---:|---:|---:|---:|---:|
| H+1 | 274 | 253 | 3 | 257 | 17 |
| J+1 | 244 | 231 | 3 | 234 | 10 |

**478 nouveaux seuils** reconnus. Sur les 13 témoins manuels, six sont reconnus sans contradiction ; sept avec une colonne auxiliaire dans le schéma historique sont volontairement hors règle, même quand le seuil réel reste `prior`. Tests synthétiques : vrai lien accepté ; prior différent, masquage du helper, réassignation et seuil auxiliaire rejetés. Aucun score n’a servi à l’admission.

Prochaine étape : recalculer la borne rétrospective sur les **491 branches admises**, vérifier que les votes hors activation sont bien le repli CUT/TWIN avant toute interprétation et auditer les 27 cas restants. La borne reste un diagnostic, pas un score prédictif. Le test du routeur causal, lui, lui laisse le choix de changer à **chaque origine**. Les seules garanties ici sont le lien déclaré avec le code et son seuil documenté ; les données et le mode de décision causal restent à vérifier séparément.

Rejouer : `python static_threshold_wiring.py REPERTOIRE_TRAME LINKS.json SCHEMA.json MANUAL.json`. Les fichiers d’entrée proviennent respectivement de [l’appariement par empreinte](../20261214_valid_oracle_implementation_link/REPORT.md), de [l’inventaire des schémas](../20261214_valid_oracle_native_schema_inventory/REPORT.md) et de sa [carte manuelle](../20261214_valid_oracle_native_schema_inventory/verified_thresholds.json). Empreinte du code d’inspection : `11971bb346ee12a941cb04e3bdb30630f216305814da9a4f5d09c7babb9203ea`.
