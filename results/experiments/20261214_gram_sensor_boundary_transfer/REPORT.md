# GRAM : le gain de certification ne couvre pas les ruptures

La politique optimisée à ±4 et conservée sans retouche certifie 21,07 % de toutes les issues contre 16,56 % avec les deux premières lectures fixes. Mais les deux reconnaissent le même nombre de traversées, **10 290** sur 47 546 en nombre (21,64 % chacune ; aucune vérification d'identité des chemins par cet essai), et tout l'excédent numérique vient des non-traversées certifiées.

| Frontière | Certifié adaptatif / fixe 1–2 | Parmi les traversées, adaptatif / fixe 1–2 |
|---|---:|---:|
| ±3 | 16,91 % / 27,41 % | 25,60 % / 41,49 % |
| ±4 | 21,07 % / 16,56 % | 21,64 % / 21,64 % |
| ±5 | 38,92 % / 34,69 % | 5,23 % / 5,23 % |
| ±6 | 60,27 % / 57,50 % | 0 % / 0 % |

Le témoin 1–4 et l'entropie sont dans le JSON. **60,27 % à ±6 n’est pas une performance de prédiction : aucune des 13 076 vraies traversées n’est certifiée.** Une méthode qui favorise le cas majoritaire peut gagner la métrique structurelle tout en n'ajoutant aucun événement identifiable. Pour la suite : traiter séparément les classes dès la fonction d’objectif et exiger un gain en traversées, pas seulement moins d’ambiguïté hors événement. Simulation exhaustive, sans données BTC.
