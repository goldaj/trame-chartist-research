# Quotient exact de l'horloge à phase cyclique libre

Protocole `69d50eab550be923aa3f9255df25dda7f24832c5`. Diagnostic synthétique : 392 488 paires de mots et 3 008 380 vérifications exactes. Aucune donnée de marché.

Pour un mot précédent p de longueur L, période circulaire minimale d, p[i+d]=p[i] sur indices modulo L. Les rotations sont exactement d mots distincts : celles de j et k coïncident ssi j−k est multiple de d. Leur compteur de désaccords est donc identique pour tout préfixe et il suffit de d compteurs au lieu de L. L'ensemble des décalages stabilisateurs est un sous-groupe de Z/LZ, d divise L. Le minimum des compteurs est non décroissant puisque chaque compteur est non décroissant, et ≤ compteur phase0 ; atteindre 2 désaccords dans **toutes** les phases ne peut donc précéder l'atteinte du seuil en phase0, à référence fixée. Inclure un cap commun préserve l'ordre. Cela ne démontre ni l'ordre des frontières successives après changement de référence ni un gain de prévision.

| Alphabet | Mots précédents | Paires | Déclenchements phase0 | Déclenchements toutes phases | Phase0 seule | Toutes phases seule | Délais max |
|---|---:|---:|---:|---:|---:|---:|---:|
| Binaire | 508 | 130048 | 125476 | 103158 | 22318 | 0 | 6 |
| Ternaire | 360 | 262440 | 257760 | 242370 | 15390 | 0 | 4 |

Le meilleur indice (première phase minimisante) change dans 108046/130048 et 184434/262440 paires, sans que cela soit une décision de marché. Exemple ternaire p=(1,0), q=(0,1,0,0,0,0) : phase0 atteint deux désaccords au pas2, le minimum sur rotations ne les atteint qu'au pas6. Le cap est 8 pour le binaire et 6 pour le diagnostic ternaire. Fréquences de l'énumération uniforme, pas estimations sur BTC. Les distributions des périodes et délais exacts sont incluses dans JSON. Cette compression ne change pas les données ni les prédictions d'un parseur correctement implémenté; ne pas l'annoncer comme nouvelle grammaire ou backtest. Reproduction `node run.js`.