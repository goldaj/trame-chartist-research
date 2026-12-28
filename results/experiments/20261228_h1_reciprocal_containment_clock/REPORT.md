# Horloge de clôture par alternance d'appartenance réciproque H+1

**Verdict : frontière nouvelle mais aucune décision directionnelle ajoutée.** Protocole fa6d722e23a35bf2d411c22253176f7513d02722. 16 SHA, 65 536 mots synthétiques, 52 670 clôtures déclenchées, 31 616 différences de première sortie vs ANY (date ou type), 84/165 histogrammes ont des frontières distinctes, 65 536 symétries et 524 288 vérifications de préfixe. TRAIN 8 734 origines dont 197 fermetures vraies (seuil 40 atteint) ; DEV 1 438 +1 438. 16 évaluations, deux sorties identiques (SHA agrégat 19b6acbca46b8c1a0bfe628e4a7bd9d6c81ce7bf5c8935e56f21a6aa9e52a270).

| Fenêtre | LAST | CURRENT | MASK | ORDER | LENGTH | AGE | ANY | FIX8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 55.015 % | 54.994 % | 55.015 % | 55.015 % | 55.015 % | 55.015 % | 54.658 % | 55.015 % |
| 2019NovDec | 56.893 % | 57.012 % | 56.893 % | 56.893 % | 56.893 % | 56.893 % | 56.718 % | 56.893 % |

### Lecture
- 26/42 fermetures vraies, 192/306 origines avec une dernière phrase réellement fermée par alternance, témoins ANY/FIX8 distincts en code sur 1227/1340 et 1144/1314 origines. Le nouvel ordre conserve une structure causale différente, pourtant **MASK, ORDER, LENGTH, AGE et FIX8 reproduisent exactement LAST à chaque décision** dans les deux DEV.
- CURRENT reproduit le précédent état JOINT : 54,994/57,012 % contre LAST55,015/56,893 ; 4R4H et 13R11H, bornes −0,360/−0,435. ANY perd (54,658/56,718 %, bornes−1,036/−0,946). NLL de MASK récente 0,683517 contre LAST0,683715, infime et sans décision changée ; ORDER et autres champs ne battent pas CURRENT.
- La fréquence synthétique de clôture ne reflète pas le support de marché. Ici la qualification est passée mais la direction ne bénéficie pas du découpage ; ne pas retuner plafond ou seuil sur ces lots. Aucun chemin intra-bougie imputé. CUT gelé non apparié, réserve fermée, aucun 60% confirmé.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Un CPU Dot, pas de prix/prévision par origine.
