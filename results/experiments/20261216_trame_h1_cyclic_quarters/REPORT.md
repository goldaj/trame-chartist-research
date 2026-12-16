# H+1 : l'ordre des quarts d'heure n'améliore pas CUT

Sur les **8 759** heures MONITOR communes de 2021, la grammaire ordonnée donne **53,57 %** de balanced accuracy contre **53,81 %** pour CUT : **−0,25 point** (IC bootstrap par blocs circulaires de 168 h, 95 % : −0,75 à +0,25 point). La table change 546 prédictions : 263 corrections, 283 dégradations. L'écart est +0,35 point au premier semestre, puis −0,83 au second. Il n'y a pas de gain reproduit.

Inverser systématiquement les étiquettes produit exactement les mêmes décisions, comme attendu d'un renommage bijectif. Le témoin sans position absolue (classe des rotations) ne change aucune décision CUT à ce seuil ; il ne valide pas une supériorité de l'ordre. Ne pas retoucher les seuils en fonction de 2021.

Repères : 8 759 heures TRAIN d'origines 2020, première origine MONITOR `2021-01-01T00:00:00.000Z`, dernière `2021-12-31T22:00:00.000Z`, aucune discontinuité de part en part du MONITOR. UTC strict et fenêtres de 60 minutes closes ; les fichiers M1 et le cache CUT ont été vérifiés avant le calcul. Réserve 2022–2026 fermée. Test BTC exploratoire, aucun ordre ni conclusion de rentabilité.

[Protocole préenregistré](PROTOCOL.md) · [Code](run.py). Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 30 python run.py DATA_ROOT`. SHA-256 M1 2020 `cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532`, 2021 `3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70`. Le cache CUT est vérifié en dur. Seuls agrégats et code sont publiés.
