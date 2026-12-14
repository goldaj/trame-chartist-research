# GRAM · Un token calculé sur 24 h oublie presque toujours les 20 premières

Protocole préalable 27f1ed36f72397000b0cc51f508a71decfd3bd8c. 355 fenêtres complètes 2020, sans aucune cible BTC. Même seuil log de 10 pb, même marge, et 16 états initiaux exhaustivement testés pour chaque suffixe. Un choc remet à zéro l'état antérieur de son actif : dès que chaque actif a eu au moins un choc, un préfixe différent ne peut plus changer l'état local.

| Suffixe | État local garanti | État local observé identique | État plat garanti |
|---|---:|---:|---:|
| 1 h | 270/355 | 302/355 | 335/355 |
| 2 h | 336/355 | 347/355 | 353/355 |
| 4 h | 353/355 | 354/355 | 355/355 |
| 8 h | 355/355 | 355/355 | 355/355 |

Dans **99,44 %** des fenêtres, le dernier bloc de quatre heures détermine totalement le token local *indépendamment du préfixe*, et dans 354/355 il reproduit l'état effectivement observé. Toutes les fenêtres se ferment mathématiquement avec les huit dernières heures. À une heure, 32 reproductions de plus que de garanties : preuve que reproduire un cas réel ne suffit pas pour garantir l'invariance. Cette grammaire a une portée calculée de 24 h mais une mémoire effective bien plus courte, sur cet échantillon. Pour tester une mémoire réellement longue, il faudra un témoin de suffixe qui la distingue et au moins un contrôle apparié. Aucun score, aucune règle ajustée, MONITOR et réserve fermés.
