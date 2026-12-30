# H+1 · Transfert de la syntaxe étendue-volume native

Préenregistrement le 30 décembre 2026 à 01 h 18 Strasbourg. Tester si l'écart de rang relatif de l'étendue et du volume, qui n'a pas franchi le LAST en J+1, se transporte à l'heure avec les mêmes variables causales mais données H1 distinctes. Pas de retuning d'horizon ou sélection à partir des résultats J1.

16 fichiers Kraken BTC/USD H1 2018 et 2019 déjà qualifiés, SHA-256 du parent wick_context. TRAIN 4 215, CAL 4 416, deux fenêtres MONITOR 1 335 origines chacune (août–septembre / novembre–décembre 2019), segmentation causale et 128 heures de chauffe, cible prochaine clôture, réserve 2022–2026 fermée. Reproduire 132 BA parent.

Étendue = (H−L)/O exacte. Rang = 2×nombre strictement inférieur + égalités sur huit heures antérieures clôturées, 17 valeurs. Tercile = min(2,floor(3×rang/16)). Dernier signe actuel inchangé ; 8 têtes : étendue et volume seuls en 3 zones ; différence et paire ordonnée des deux terciles ; mêmes deux codes mais uniquement volume à t−7, rang calculé sur ses huit antécédents ; étendue et volume seuls en 17 rangs. Formation par fréquences de classe TRAIN et masse 4/k, règle identique parent ; aucune sélection CAL ou MONITOR.

Fixtures exhaustives 3^8×3, échelle positive de prix/volume, bornes, identité si volume courant et retard identiques, préfixes inchangés. Bootstrap circulaire 1 000 blocs de 24, graines inchangées 20261229+k. BA, borne absolue, gain vs LAST/COUNT, marges classe R/D, alias exacts, contre deux marges et retard respectif des deux bras croisés. 16 nouveaux scores. Deux replays exacts, un thread et ≤60 s par reprise. Aucune promotion sans confirmation indépendante et transport, pas de prix, de poids ni de prévisions par cas publiés.
