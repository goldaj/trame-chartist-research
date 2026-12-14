# D1 : apprendre l’amplitude ne suffit pas à prévoir le signe

**1 092 jours TRAIN**, **1 826 jours test** 2017–21, avec le même signal d'entrée et le même label de direction. Les 1 826 sens recalculés à partir des clôtures Bitstamp coïncident avec ceux de TWIN. La séparation purge la cible TRAIN arrivant exactement à la première origine de test.

| Cible d'apprentissage | Précision équilibrée | Réparations / dommages vs TWIN | Brier direction |
|---|---:|---:|---:|
| TWIN | **54,521 %** | 0 / 0 | — |
| Sens binaire | 50,701 % | 408 / 460 | 0,249937 |
| Quatre classes sens × amplitude | 51,006 % | 409 / 457 | 0,249993 |
| Rendement continu Huber | 49,608 % | 414 / 484 | — |

L’ordinal améliore le témoin binaire de **0,305 point** mais demeure 3,515 points sous TWIN, avec un Brier très légèrement dégradé. Aucune variante retenue. Sur les **1 258 grands mouvements connus après coup**, ordinal **50,497 %** contre TWIN **55,329 %** ; sur les 568 autres jours, **52,008 %** contre **52,393 %**. Ces strates n'ont jamais servi à décider si l'on prédit une date. La piste « anticiper l’amplitude avant de sélectionner un expert » reste différente du simple apprentissage en quatre catégories.

8 archives annuelles épinglées, dernière clôture source d’entrée à 23 h UTC du jour précédent l’origine. Précontrôle UTC sur trois cas ; le vecteur attendu de la fixture à sept rendements a été corrigé avant le fit, sans modifier les règles de classe. Deux jours TRAIN incomplets écartés. Rejeu `python replay.py DOSSIER_ARCHIVES TWIN.npz` avec NumPy/scikit-learn, agrégats dans [metrics.json](metrics.json). Aucune ouverture de la réserve.
