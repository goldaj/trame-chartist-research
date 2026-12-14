# VALID · Une mesure d’âge stable en signe malgré des paquets indistinguables

Sur les **238 fenêtres brutes vérifiées** au point 339 (166 092 lignes), le profil LIFO donne une date moyenne exacte dans **229** fenêtres à la milliseconde, **160** en paquets de 100 ms et **92** en paquets de 1 s. Les amplitudes maximales de l’intervalle sont respectivement **1 192 ms**, **1 192 ms** et **20 280 ms** (arrondies au ms supérieur). Le seul renversement de l’ordre imprimé ne donne que 8 différences à 1 ms, alors que le certificat en voit 9 ; il ne suffit pas à certifier l’exactitude. Les deux ordres effectivement rejoués sont tous dans l’enveloppe.

Aucune des 238 fenêtres n'est ambiguë pour le côté du milieu de fenêtre de 12 min **au sein d'une résolution**. Les totaux avant/après valent 85/153 à 1 ms et 100 ms, et 84/154 à 1 s ; les totaux seuls ne mesurent pas la stabilité date par date. Le test pondéré indique aussi que certains milieux sont irréalisables. Les archives perdues ou restées en métadonnées n’entrent pas dans le calcul ; toutes les empreintes des bruts lus sont contrôlées. Paquets artificiels et dates d'exécution, sans hypothèse sur l'horloge de réception. Pas de label, fit, score directionnel ni nouveau seuil de panel.

`python run.py MANIFEST.json CACHE_DIR` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).
