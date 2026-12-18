# BTC H+1 — la phase des harmoniques comme grammaire de rythme

Question : deux heures avec les mêmes amplitudes fréquentielles peuvent avoir une forme différente. Sur les 30 rendements logarithmiques de deux minutes dans une heure entièrement close, calculer la FFT réelle X. Pour k=1,2,3, coder les parties réelle et imaginaire de X[k]²·conj(X[2k]), divisées par (somme des carrés de |X|)^(3/2), plancher 1e-18. Le couple de champs indique la phase relative entre un mouvement et son harmonique double, pas l'heure absolue du mouvement.

- Socle : rendement net, RMS des rendements, énergie relative des fréquences k=1,2,3,4,6 (diviser par la somme |X|², plancher 1e-12). 
- Témoin : phases uniformes indépendantes pour les fréquences 1 à 14 (graine 34201), mêmes magnitudes exactes et composantes DC/Nyquist inchangées. Recalculer les six champs mais conserver le socle original. Un simple décalage temporel n'est pas un témoin : les six champs invariants à ce décalage le conserveraient.
- Fixtures : translation circulaire des incréments (six champs invariants), inversion de signe (change leurs signes), spectre à un seul pic sans fréquence double (produit nul).
- Correction logistique offset CUT, standardisation TRAIN, ridge 0,003, intercept libre. Ajuster sur 17 517 origines 2017–18, score seulement sur les 8 760 origines de développement 2019. Labels indépendamment reconstruits aux clôtures, 2020/21 non scoré, réserve 2022–26 fermée.
- Balanced accuracy, corrections/erreurs introduites, borne inférieure appariée 95 % bootstrap par semaines (2 000, graine 34202). Pour continuer, battre CUT avec borne positive et battre socle et phases permutées. Score exploratoire uniquement.
