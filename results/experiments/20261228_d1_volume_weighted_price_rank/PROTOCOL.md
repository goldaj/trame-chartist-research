# Protocole gelé — rang de clôture pondéré par le volume

Hypothèse : une position dans la distribution historique des clôtures pondérée par volume peut distinguer un niveau souvent revisité en forte activité d’un niveau fréquent simplement en temps. Ce proxy n'est pas VWAP ni un volume à chaque prix ou une mesure d'ordre agressif.

- Bitstamp BTC/USD, CSV épinglé a8f2da91cb00fce75117ba5bf000384f240abd56, lignes 1–3654 (FNV8bc16902c74ab2e0), six fenêtres relecture 2015–19/2020–21, amorce 17, cible signe clôture t+1. Aucun 2022–26.
- Rang de c_t parmi les 16 clôtures antérieures : (nombre strictement inférieur + demi-égalités)/16. Version pondérée : somme des volumes antérieurs sur ces mêmes clôtures (demi-égalités) / volume total. Trois classes [0,1/3),[1/3,2/3),[2/3,1] ; masse nulle symbole distinct. Fixe avant résultats.
- LAST, COUNT-RANK, VOLUME-RANK, JOINT des deux rangs, ROT (rotation d'une position de la seule pondération), REVERSE (inversion attribution volume), LAG (rang pondéré calculé une clôture avant), DIFF (signe de différence de rangs, masse nulle neutre). Conserver le signe actuel dans chaque symbole. Contrôles ROT/REVERSE préservent les marges mais cassent l'appariement, LAG préserve paires antérieures. 
- Dictionnaires conditionnels de classe équilibrée, lissage masse totale uniforme 4, seuil >1/2, TRAIN croissant avant chaque fenêtre, agrégats BA, NLL et R/H, comparaisons appariées, bootstrap circulaire 1000 blocs 30j graine20261228+année. Huit bras par six fenêtres, aucune sélection sur DEV. Vérifier invariance affine croissante, volume uniforme et nul sur 4096 fixtures.
- CPU <60s, code et agrégats seulement; pas de redistribution prix/poids/prédictions. Pas de promotion, réserve fermée, TWIN non apparié. 
