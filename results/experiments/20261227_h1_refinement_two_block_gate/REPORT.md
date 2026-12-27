# Raffinement directionnel : préfiltre par deux semestres à H+1

[Protocole](PROTOCOL.md) préenregistré `b1102549f3c749092b43330bb22d5192f8a0d515`, [correction technique avant fit](CORRECTION.md) `aa896999e402caaeb0bedce1d009a2f3bcb88ce7`. 8725 TRAIN (4309/4416), 2858 TEST en deux segments, 6 fits et5 règles GATE déterministes =11 bras. Deux sorties identiques (SHA-256 résultat natif `6b3e41c27e4e1be411e8744bd9314b8fa05fd147f5ad9272111c4e8945a802fc`). Identité vérifiée dans tous les histogrammes. Même support, mêmes labels ; calcul de potentiel empirique et de correction sur TRAIN, aucune sélection TEST.

| Raffinement | Potentiel TRAIN S1 pp | S2 pp | Global pp | Oracle TEST pp | Cellules support | Cellules validées GATE | BA FREE % | BA GATE % | Borne GATE Δ pp |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MAG | 0,000 | 0,000 | 0,000 | 0,000 | 4 | 0 | 55,987 | 55,987 | 0,000 |
| VOL | 0,000 | 0,000 | 0,000 | 0,000 | 4 | 0 | 55,987 | 55,987 | 0,000 |
| LOC | 0,000 | 0,221 | 0,000 | 0,299 | 4 | 0 | 55,987 | 55,987 | 0,000 |
| BODY | 0,128 | 0,203 | 0,163 | 0,010 | 4 | 1 | 55,997 | 55,997 | -0,472 |
| JOINT | 0,282 | 1,107 | 0,539 | 1,620 | 17 | 2 | 56,444 | 56,456 | -0,167 |

LAST=55,987 %. MAG/VOL n'ont aucun gain de Bayes empirique sur les deux semestres, global ou TEST ; même les meilleures décisions rétrospectives reproduisent le sens de LAST. LOC présente une masse contradictoire seulement en deuxième semestre, zéro cellule validée et aucun changement causal. BODY une cellule stable,64 bascules (33 réparations/31 dégradations), gain minime sans borne positive. **JOINT :** potentiel global TRAIN +0,539 pp, mais hétérogène S1 +0,282/S2 +1,107. GATE conserve 2 sur17 cellules assez fréquentes (128 bascules, 69 réparations/59 dommages), 56,456 %, borne−0,167 pp ; FREE56,444 %,315 bascules,163/152, borne−0,558. Le filtre réduit les bascules de 59,4 % sans dégrader le score brut, mais l'intervalle de gain contre LAST reste négatif à sa borne. Même l'oracle TEST de ce menu plafonne57,607 %. Il serait donc injustifié de retuner cette combinaison pour viser60 % sur ce lot.

Conclusion : l'identité détecte les raffinements inutiles avant entraînement, le contrôle semestriel réduit instabilité et nombre de corrections. Ce n'est pas un gain directionnel robuste et pas une validation du filtre sur population. À réemployer pour les nouvelles sources indépendantes, pas recommencer les seuils mêmes données. Pas de promotion, CUT non apparié, réserve fermée. [Code](runner.py) · [Métriques](METRICS.json).