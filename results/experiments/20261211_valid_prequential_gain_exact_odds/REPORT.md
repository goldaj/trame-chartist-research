# Le gain de compression filtre surtout le conflit déjà connu

262144 comparaisons exactes sur 65536 mots ; le produit des cotes et le cumul flottant donnent exactement les mêmes frontières, signes et âges. Les 16512 clôtures principales sont retrouvées au même instant par le conflit seul dans 16512 cas. Le conflit seul ajoute 1904 clôtures, et 0 sont déplacées. Les seuls ajouts suivent l’histogramme `[0,0,0,0,0,0,0,1904,0]`.

Un score de compression n’ajoute donc pas un nouveau mécanisme de calendrier si les dates communes sont identiques ; il peut servir de garde. Comparer le conflit seul sur support identique avant d’interpréter un résultat. Aucun ajustement BTC.
