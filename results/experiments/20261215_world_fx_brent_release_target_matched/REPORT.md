# WORLD · Le gain de calendrier du Brent ne se retrouve pas sur les publications EUR/USD

247 semaines communes avec une seule origine par source ; **aucune des deux publications ne tombe le même jour** sur ce lot. Entraînement apparié sur 144 semaines. Même décodeur, mêmes semaines de test (49 en 2020, 51 en 2021), mais chaque source garde sa propre prochaine édition comme cible. Les fenêtres sont appariées pour ce diagnostic historique, pas comme condition disponible à l'avance.

| Cible par publication | Retours seuls 2020 → 2021 | Boucle stricte | Taille et âge | Taille, âge et trajet |
|---|---:|---:|---:|---:|
| Brent EIA/ALFRED | 41,12 → 50,25 % | 41,12 → 53,03 % | 60,69 → 43,94 % | 61,47 → 43,94 % |
| EUR/USD Fed/ALFRED | 68,45 → 57,22 % | 70,83 → 57,22 % | 64,29 → 47,13 % | 59,52 → 46,74 % |

Le modèle continu FX dépasse 60 % dans un petit lot puis retombe sous ce seuil ; la boucle n'améliore plus rien en 2021, et l’information du calendrier dégrade la direction sur les deux lots FX. Un score 2020 élevé ne renseigne ni sur le cours EUR/USD négocié, ni sur BTC. Les dates de première publication avec marge conservatrice, les mutations futures et les mêmes modèles sont hérités du [pilote Brent](../20261215_world_brent_release_clock_target/PROTOCOL.md). Seuls le code et les agrégats sont publiés, réserve fermée.
