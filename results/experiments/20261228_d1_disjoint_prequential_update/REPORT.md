# J+1 — mise à jour après révélation de la vraie réponse

[Protocole](PROTOCOL.md) épinglé à 2c4038c6068688fcdb3901262dd46135dbc42ccf. Cinq familles de codes déjà gelés, trois modes, six fenêtres ; une prédiction précède toujours l'ajout du résultat effectivement observé. 3 840 mini-fixtures (modification d'étiquette future, préfixes inchangés), 15360 recomptages de fixtures, 915 recomptages de cohorte exacts. Première prédiction égale dans les trois modes pour chacun des trente cas ; 30/30 BA des têtes gelées reproduites exactement.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020/21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST-FIXED | 44.059 | 53.068 | 46.597 | 44.368 | 51.005 | 57.362 |
| LAST-CUMUL | 43.377 | 50.092 | 47.595 | 50.946 | 51.005 | 57.362 |
| LAST-ROLL | 42.828 | 47.839 | 46.567 | 46.571 | 51.005 | 57.362 |
| MIN-FIXED | 49.056 | 52.161 | 48.040 | 55.600 | 51.370 | 55.434 |
| MIN-CUMUL | 49.708 | 52.106 | 47.226 | 55.600 | 51.370 | 55.434 |
| MIN-ROLL | 47.779 | 50.348 | 48.607 | 50.161 | 51.370 | 55.269 |
| REVERSE-MIN-FIXED | 44.612 | 52.418 | 46.796 | 55.674 | 51.620 | 56.011 |
| REVERSE-MIN-CUMUL | 48.798 | 52.363 | 47.134 | 55.674 | 51.620 | 55.667 |
| REVERSE-MIN-ROLL | 45.339 | 49.130 | 47.687 | 54.109 | 51.620 | 56.724 |
| CLOSE-FIXED | 46.422 | 48.269 | 45.902 | 49.776 | 51.005 | 54.259 |
| CLOSE-CUMUL | 45.755 | 50.064 | 46.657 | 48.268 | 55.456 | 54.583 |
| CLOSE-ROLL | 42.579 | 51.328 | 47.349 | 47.525 | 55.274 | 53.728 |
| SIGNED-FIXED | 44.059 | 49.954 | 49.958 | 47.097 | 47.046 | 57.362 |
| SIGNED-CUMUL | 48.197 | 48.068 | 46.611 | 51.131 | 46.367 | 57.362 |
| SIGNED-ROLL | 44.807 | 46.740 | 51.498 | 49.459 | 46.150 | 56.838 |

BA en %. **CLOSE-CUMUL 2019** : 55.456 contre 51.005 gelée et LAST même mode, 44 réparations/30 dégradations, borne +0.927 pp. Mais en 2020/21 CLOSE-CUMUL 54.583, vs gelée borne -1.363 et vs LAST -4.368. REVERSE-MIN-ROLL 56.724 vs sa tête gelée 56.011, borne -0.653 ; sous LAST 57,362. SIGNED-CUMUL et les trois LAST prennent les mêmes décisions 2020/21. L'apprentissage après réponse réelle peut contribuer sur certaines anciennes périodes ; aucun gain robuste transporté sur ces familles. Ce test n'épuise pas le principe préquentiel, il n'autorise pas de choisir le mode ou la fenêtre après lecture. Aucune réserve ni promotion. 90 évaluations (30 replays gelés et 60 nouvelles). [Agrégats](metrics.json) · [Code](run.js), fichier Bitstamp épinglé pré-2022 et vérification FNV1a64 exigée. Pas de données ou de poids publiés.
