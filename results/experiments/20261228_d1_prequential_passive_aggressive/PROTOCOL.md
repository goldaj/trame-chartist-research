# Protocole gelé — apprentissage passif-agressif après chaque clôture

Hypothèse : une correction à marge insuffisante, mise à jour après révélation de la vraie réponse, peut suivre un changement de relation sans nouveau fit de batch. Le seul objectif est la prochaine clôture, chaque prévision comptée une fois avant update.

BTC/USD Bitstamp CSV épinglé a8f2da91cb00fce75117ba5bf000384f240abd56, lignes1–3654 FNV 8bc16902c74ab2e0, même 33 jours d'amorce et champs de `20261228_d1_honest_prefix_tree`: intercept, dernier signe, sept précédents, quatre bits amplitude/volume/range/position bougie. Features ±1 (intercept+1), norme L2 unitaire. Six fenêtres 2015–19/2020–21, t+1 signe, TRAIN croissant antérieur.

PA-I: pour chaque z connu, perte hinge max(0,1−y<w,x>), tau=min(C_y,loss/||x||²), w←w+tau*y*x. C_y=.05×N_train/(2*n_y) fixé sur TRAIN initial, aucune recherche de C. Un passage chrono TRAIN de zéro, et moyenne cumulative après chaque étape. Huit bras : LAST-FULL classe équilibrée, PA-LAST-FROZEN/ONLINE (intercept, signe), PA-RICH-FROZEN/ONLINE, AVG-RICH-FROZEN/ONLINE, PA-RICH-DELAY (un retour supplémentaire de retard). Chaque prédiction évaluée, puis étape après réalisation; DELAY n'intègre que label précédent à cette étape. Copies indépendantes des fits, seuil >0. Comparer gelé vs online à features identiques, et LAST apparié. 32 fixtures formule, BA brut R/H, bootstrap1000 blocs 30j graine20261228+année, borne5% descriptive; 48 évaluations. Pas de NLL (scores marge non calibrés). 

CPU<60s, code et agrégats, aucun poids/prix/prévision par origine publié. Aucun choix selon DEV ni réserve 2022–26; TWIN non apparié, pas de promotion.
