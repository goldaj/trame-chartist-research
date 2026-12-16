# J+1 — Coupe à mi-volume : pas de deuxième année proche de 60 %

Rejeu des candidats [du pilote à mi-volume](../20261216_d1_median_volume_clock/REPORT.md), sans changer l’encodage ni le seuil. Deux lots de 365 jours, amorces de 345 et 710 origines avant la garde de vingt jours. Même repère TWIN et mémoire glissante 180 jours.

| BA directionnelle | 2018 | 2019 |
|---|---:|---:|
| TWIN | **49,917 %** | 52,500 % |
| Coupe fixe à midi | 46,366 % | 52,898 % |
| Coupe à mi-volume réel | 48,281 % | **54,461 %** |
| Volumes tournés | 45,503 % | 48,395 % |
| Borne basse absolue 95 % du candidat | 44,452 % | 49,795 % |

En 2019 le candidat bat TWIN de +1,961 point, avec 69 corrections et 62 dégradations ; l’intervalle apparié [−3,819 ; +8,068] inclut zéro. Brier : 0,248630 contre 0,249317 (mieux, mais incertain). En 2018, il est sous TWIN de −1,637 point [−5,691 ; +2,333] et le Brier est plus mauvais. Sur les quatre lots 2018–21, le candidat bat TWIN en point deux années sur quatre ; seule l’année 2020 approche le seuil, sans l’atteindre. Pas de validation ni nouvelle grille. Le [transfert horaire M1](../20261216_h1_minute_volume_cut/REPORT.md) était lui aussi négatif.

Horloge UTC et refus des trous vérifiés ; exécuter `python check.py volume.py parent.py loader.py` dans le même environnement de données gelé, verrou J1 et CPU un fil. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
