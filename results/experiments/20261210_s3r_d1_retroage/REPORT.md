# D1-886 · Le routeur causal RETRO-AGE conserve toujours le TRAIN long
Sur **530 journées de contrôle interne** 2015–16, aucune des six cases ne réunit à la fois 40 cas et le gain de Brier préspécifié (0,001) pour justifier le recentrage de TRAIN. Une seule case dépasse le gain mais ne compte que 25 cas. Deux cases sont vides (corrections exactement égales). Le routeur ne bascule donc **aucune des 1 826 dates** 2017–21 et reproduit le modèle TRAIN long octet pour octet au niveau des probabilités.

Précision équilibrée : routeur / TRAIN long **53,546 %**, récent **53,011 %**, moyenne **53,046 %**, TWIN **54,521 %**. La diversité observée par oracle ne se convertit pas en gain avec ces caractéristiques. Le critère d’aiguillage interne utilise un point de départ 0,5 faute de TWIN pré-2017 ; le score final ne retouche pas le seuil TWIN. Aucun apprentissage MONITOR ni accès à la réserve ; embargo contrôlé, précontrôle UTC et deux replays privés identiques. Ne pas assouplir les conditions sur le score MONITOR.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/retroage_d1_886.py /tmp/retroage886`.
