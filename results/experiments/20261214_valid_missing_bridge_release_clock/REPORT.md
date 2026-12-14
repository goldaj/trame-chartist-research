# VALID · Le pont récupère des clôtures, mais sa date compte

Sur **25 515 cas** synthétiques avec deux incréments adjacents inconnus et leur somme possible, le pont admis à la seconde position donne **15 530** fermetures contre **6 160** sans cette somme : 9 370 récupérées et 720 fermetures avancées par rapport au témoin avec indépendance. Les certificats analytiques reproduisent exactement l’énumération des complétions. Mais antidater le pont à la première position introduit **950 clôtures seulement anticipées ou seulement présentes** à tort. Dans l’exemple, la somme +1 n’est disponible qu’au pas 5, alors que le calcul fautif émet au pas 4.

Le gain porte sur la **mesure**, pas sur la qualité prédictive. Pour des prix réels, joindre le rendement brut entre clôtures attestées et propager la contrainte sur les catégories admissibles ; la quantification non linéaire séparée des deux mouvements ne préserve pas leur somme. Aucun marché, score ou fit.

`python run.py` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).
