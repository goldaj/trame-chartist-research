# Préenregistrement H1 · flèche binaire des tétragrammes

Transport natif à huit clôtures horaires du [protocole J1](../20261230_d1_tetragram_boundary_arrow/PROTOCOL.md), même alphabet et seuils, aucune optimisation. [Parent H1](../20261230_h1_native_half_motif_recurrence/REPORT.md) pour témoins et partitions.

- 16 fichiers BTC/USD Bitstamp H1 antérieurs à 2022, SHA-256 épinglés dans le code ; grille UTC, discontinuités segmentées, amorces 128 heures. TRAIN 4 215, CAL 4 416, deux fenêtres TEST 2019 août–septembre puis novembre–décembre 1 335 origines chacune. Cible hausse stricte à t+1.
- Bit 1 si hausse stricte, sinon 0. A4=0010−0100, B4=1101−1011 et signe du contraste ARROW4 ; témoin BOUND3 orienté réduit aux bords ; JOINT signes A4/B4, ROT rotation d'un bit, REV renversement (équivalence attendue), LAG7 retard sept heures. Dernier bit natif commun. Rejouer LAST/COUNT8. 16 nouveaux scores +4 témoins.
- Décodeur TRAIN, lissage 4/k, support ≥5 labels/classe, repli LAST. BA, borne bootstrap unilatérale 95 % appariée, 1000 blocs 24 h, graines parent ; réparations et dégradations par classe, plafonds libres/duals. Comparaison témoin de frontière, ROT/REV/LAG, LAST et COUNT8. 
- Contrôles 4 096 mots douze bits, identité de frontière et vérification indépendante des comptes, miroir, complément, contre-exemple ; 364 préfixes recalculés, 4/4 BA parent, 16 SHA, deux reprises identiques à un CPU. Pas de prix ni vecteurs individuels, pas de réserve 2022–26, pas d'ordre ni PnL.
