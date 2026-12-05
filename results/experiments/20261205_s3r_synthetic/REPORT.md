# TRAME S3-R : qualification synthétique de CX1 et des langages concurrents

**Décision : garder CX1-32 et CX1-96 pour le prochain comparatif ; ne pas choisir CX1-192 par principe.** Les tests montrent que la diversité peut être utile, pas que le maximum de champs gagne. Ils ne mesurent aucun avantage sur BTC. Aucune source de marché ni partition réservée n'a été lue.

- [Hypothèses détaillées, dont le supertoken du propriétaire](../../../research/s3r_synthetic/HYPOTHESES.md)
- [Protocole avant le run complet](../../../research/s3r_synthetic/PROTOCOL.md) · [Code et commandes](../../../research/s3r_synthetic/README.md)
- [Matrice complète](MATRIX.md) · [Contrastes directs post-hoc](CONTRASTS.md) · [JSON complet compressé](metrics.json.gz) · [Manifeste](manifest.json)

## Mesures centrales

Le tableau affiche la log-loss commune en **bits par origine sur le prochain rendement** ; plus bas = meilleur. Ce n'est pas le score des mots faciles de la grammaire. « 32/96/192 » est le nombre de champs **par token** avant aplatissement des quatre positions causales. Les bras B1 et L1b ont des sources supplémentaires de contexte et servent à isoler ces apports, pas à faire un classement global.

| Monde construit | Prior sans signal | RAW79 | CX1-32 | CX1-96 | CX1-192 | 32 répété six fois |
|---|---:|---:|---:|---:|---:|---:|
| IID | **2,8613** | 2,8963 | 2,8978 | 2,9012 | 2,9074 | 2,9225 |
| Forme | 2,6547 | 2,5029 | 2,4575 | 2,4595 | 2,4602 | **2,4525** |
| Événement | 2,8799 | 2,8113 | 2,8097 | 2,8185 | **2,8056** | 2,8226 |
| Mèches | **2,8725** | 2,8899 | 2,9053 | 2,9188 | 2,9269 | 2,9236 |
| Texte arrivé | 2,8833 | **2,6195** | 2,6978 | 2,6288 | 2,6547 | 2,7421 |
| Innovation | 2,8872 | 2,7710 | 2,7682 | **2,7256** | 2,7311 | 2,7907 |

### Ce qu'on apprend sur CX1

1. **Les 96 champs peuvent apporter quelque chose.** Dans le monde Innovation, −0,0426 bit/origine contre CX1-32 et −0,0651 contre les 32 champs copiés. Les intervalles descriptifs de ces deux contrastes ciblés excluent zéro sur ce panel construit. La BA atteint 69,28 % (RAW79 : 65,14 %) et le CRPS 3,678 bps (RAW79 : 3,875). La MAE d'amplitude à 96 champs est 3,470 bps, proche de celle à 32 champs (3,469) : pas de victoire uniforme sur chaque métrique. À 192 champs, la log-loss remonte de 0,0055 bit ; l'intervalle de cette petite différence inclut zéro.
2. **La largeur ne prouve pas la diversité.** Dans Forme, CX1-32, 96 et 192 font mieux que RAW79 en log-loss dans ce panel, mais ni 96 ni 192 ne se distingue de 32. Le bras copies est légèrement devant en moyenne, sans différence claire face à CX1-32. Un probe post-hoc à une dimension montre pourquoi une copie peut aider ExtraTrees sans rien ajouter aux données : sur 128 graines, six copies rapprochent le seuil moyen de la frontière fabriquée (écart 0,291 → 0,087), alors qu'un arbre à seuil optimal reste à 0,0005. Ce probe illustre un biais du séparateur ; il n'établit pas à lui seul pourquoi chaque ligne du benchmark a bougé. [Outil](../../../research/s3r_synthetic/sonde_copies.py) · [Sortie](sonde_copies.json)
3. **La compression n'est pas gratuite.** L'ACP fusionnée ne bat pas CX1-32 dans Forme (2,4792 contre 2,4575). Dans Innovation, elle tombe à 2,7991, derrière RAW79. Ce rejet porte sur cette projection non supervisée, pas sur l'idée d'un token groupé. Dans Forme, le temps moyen ajustement + prédiction est d'environ 0,135 s pour 32 champs, 0,431 s pour 96 et 0,877 s pour 192 sur cette machine, hors encodage et transformations communes. À profondeur et nombre d'arbres égaux, ce n'est pas un budget de calcul égal.
4. **Le contrôle nul tient.** Sur IID, le prior TRAIN reste meilleur que tous les codecs sur la log-loss. Une BA ponctuellement au-dessus de 50 % ne renverse pas ce constat. Les variantes plus riches ne font pas surgir de prévisibilité légitime dans une marche sans signal.

### Ce qu'on apprend sur les autres familles

| Piste | Résultat et décision |
|---|---|
| P1, E1, HIER1 | P1 est compétitif sur Forme sans gain net contre RAW79 dans l'intervalle descriptif ; E1 a le meilleur CRPS du tableau complet dans le monde Événement (3,012 bps), mais le logit à 12 retards a la meilleure log-loss (2,7851 contre 2,7952). La bonne métrique change la lecture. HIER1 testé avec blocs réellement clos ne montre pas de supériorité régulière. |
| F1, REL1, L1a | F1 peut garder un signal de signe (par ex. BA 68,66 % dans Innovation) tout en détériorant la distribution (2,8402 contre 2,7710 pour RAW79). Tester plus tard l'ordre et les queues avec une tête adaptée. REL1 et le langage contrôlé L1a ne montrent pas de gain robuste ici ; L1a est un encodage de faits identiques, pas du NLP préentraîné. |
| V1 et PST1 | V1 est confronté aux mêmes fenêtres de 16 valeurs ; il ne l'emporte pas systématiquement et se dégrade sur IID. PST1 ne surpasse pas clairement son professeur direct ni V1 de manière uniforme. PST1 emploie des labels auxiliaires TRAIN : ni lui ni son professeur ne sont des bras à information d'entraînement égale aux autres. |
| B1 | Avec le **même OHLCV**, la vue qui explicite les mèches bat la vue brute dans le monde où le signal est précisément une asymétrie de mèche : 2,5065 contre 2,8051. Le résultat contrôle que le pipeline peut faire ressortir un signal volontairement injecté. Ce n'est pas un fait de marché. |
| L1b | Dans le monde où un bulletin fictif influence le prochain mouvement après son arrivée, le contenu typé apporte de l'information au-delà de ses métadonnées : 2,2297 contre 2,5324. Le bras ne teste ni l'information de presse, ni un modèle de langue, ni un avantage de marché. |
| I1 | L'historique résiduel, avec la même tête de sortie, ne bat pas son témoin simple dans Innovation (2,7632 contre 2,7445 en log-loss). La variante où la tête prédit explicitement une distribution de correction n'a pas été exécutée. |

## Intégrité et limites

- **6 mondes, 3 cohortes par monde, 27 bras par cohorte**, soit 486 lignes appariées, pas 486 essais indépendants ni 486 entraînements. Chaque cohorte a 840 origines auxiliaires, 980 d'entraînement et 700 de test, réparties par épisode sur trois jeux disjoints. Les règles de certains mondes correspondent volontairement à certains descripteurs.
- Les [11 contrôles](tests.txt) passent : futur perturbé, horizon et limite de 79 rendements, horaires de disponibilité des bulletins, absence de clôture future en multi-échelle, indépendance des épisodes et absence d'ajustement des transformations sur TEST notamment. Le protocole expérimental a été figé dans un commit local avant le run entier. Le [replay complet](replay.txt) retrouve les **486 scores** et les empreintes des modèles et prédictions, à chronométrage près.
- Ce sont des comparaisons de **représentations devant des arbres sur quatre positions aplaties**, pas une preuve sur un modèle de prochain token autoregressif ni un test bout en bout de toutes les architectures imaginées. Les intervalles par épisodes ne corrigent pas la multiplicité ; les contrastes directs et la sonde de copies sont post-hoc, signalés comme tels.
- Les fichiers bruts utiles (métriques, deltas par épisode, classes, empreintes TRAIN/TEST, empreintes d'états, sondes et tests) sont archivés. Les arbres binaires ne sont pas distribués ; leurs états sont refabriqués par la commande de replay dans l'environnement épinglé.

**Suite recommandée :** comparer CX1-32 et CX1-96 dédupliqués à RAW79 et P1, avec un budget de calcul rapproché, un témoin fort et une deuxième famille de modèles qui ne tire pas avantage des doublons de la même façon. Conserver CX1-192 comme ablation, pas comme choix par défaut. Toute campagne réelle et toute ouverture de jeu réservé demandent un protocole et une autorisation séparée.
