# H+1 · Transfert de l'alignement plage-volume, préenregistrement

29 décembre 2026, 15 h 01 (Europe/Paris), avant calcul. Le J+1 n'a pas confirmé un avantage d'ALIGN. Tester son transfert H+1 (information à fréquence différente) sans retoucher alphabet, durée ni témoins après résultats.

- Population native Bitstamp BTC/USD, 16 archives SHA déjà admises, TRAIN 2018 I–VI 4215 origines, TEST 2019 VIII–IX et XI–XII, 1335 chacune. Cible strictement clôture→clôture suivante. Réserve 2022–26 fermée.
- À chaque origine, huit expansions de plage (high-low normalisée par clôture précédente, comparaison d'entiers exacte) et huit expansions strictes de volume, toutes clôturées. Les 8 précédentes expansions de volume constituent OLDER. Dernier signe de clôture et COUNT8 restent témoins.
- Pour chaque paire de mots binaires, désaccord simultané D0 et deux décalages de 1. ALIGN=(dernier signe, D0, signe(Dlead-Dlag)). ROT tourne uniquement volume, REV l'inverse, OLDER les huit précédentes. MISMATCH conserve D0 seul, RANGE-COUNT et VOL-COUNT les histogrammes seuls, LEAD et LAG séparés, MISMATCH-OLDER témoin décalé.
- 65 536 couples binaires, réversion et permutation des axes, supports réalisables ; test de conservation par préfixe. Lissage total 4 identique au parent, ajustement TRAIN seulement. Rejouer deux fois exactement, 1000 blocs circulaires de 24 heures par fenêtre, comparaison appariée vs LAST, COUNT8, MISMATCH, ROT et REV. Pas de seuil optimisé ni de réutilisation future.
- Échec si absence d'avantage robuste face aux témoins et sur les deux fenêtres ; un score élevé isolé ne sera pas promu. Publier uniquement agrégats, pas de prix ou prévision individuelle.
