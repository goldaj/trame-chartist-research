# GRAM · Trois différences signées suffisent

Pour trois canaux, compter les différences entre classements inverses dans les paires 012/210, 120/021, 201/102. Soit D la somme des trois différences d. Chaque classement direct vote pour deux arêtes du cycle et contre la troisième ; sa permutation inverse change les signes. À permutation près, les trois marges sont donc D−2dᵢ. Le cycle strict existe si **D > 2 max(d)** ou **D < 2 min(d)** ; toute marge nulle est exclue. Ajouter un couple de votes inverses ne change pas la décision finale (pas nécessairement la première frontière).

Vérifié contre les marges explicites sur **335 923** mots et préfixes (longueurs 0–7), en deux exécutions. À cinq votes : 540 cycles, comme précédemment. À six votes : 180 cycles malgré 30 900 mots avec une marge nulle. Même frontière, pas de nouvelle grammaire, pas de marché ni entraînement.
