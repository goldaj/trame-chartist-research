# Couper seulement quand le sens ne dépend plus de l’ordre des ex æquo

Ici, un paquet réunit deux incréments simultanés (A, B). L’aire orientée discrète dépend de l’ordre. Le terme inter-paquets `g` est observable ; les ordres internes laissent une demi-largeur `h = somme |a*b|`. Les extrêmes `g-h` et `g+h` sont atteignables en orientant chaque paquet indépendamment. La coupe attend le premier préfixe proche du point de départ dont l’intervalle exclut zéro. Elle ne requiert pas un retour exact, contrairement au [retour croisé à horloge atomique](../20261211_gram_cross_asset_atomic_ties/REPORT.md).

Sur **59 049** mots synthétiques, **11 408** ferment (19,3 %), contre **32 592** si A précède systématiquement B et **27 096** si on ignore l’ordre interne en traitant chaque paquet comme un mouvement diagonal. Date, présence ou signe diffèrent dans respectivement **22 200** et **17 128** mots.

Deux mots ont les mêmes cinq paquets, la même durée et le déplacement final (−1, −1). L’ordre `(-1,-1),(-1,0),(0,-1),(1,0),(0,1)` donne l’enveloppe **[1,3]** à la coupe ; échanger les axes donne **[−3,−1]**. Deux rejeux identiques, **66 429** préfixes comparés à l’énumération indépendante et **295 245** contrôles de stabilité, échange des axes validé.

C’est une certification de géométrie sous le modèle atomique, pas une prévision. Pour la suite : l’intervalle ne garantit rien sur l’ordre de **paquets adjacents** si leur disponibilité se chevauche. Sur des données antérieures à 2022 avec horloges qualifiées, mesurer d’abord le nombre de signes robustes et la masse d’erreurs du repère accessible, puis comparer mêmes dates, mêmes durées et témoin à densité équivalente. Pas de score BTC ni d’ajout au registre.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). Rejouer `python run.py`.
