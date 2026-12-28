# Protocole gelé — contraste signé des queues d'amplitude

Hypothèse : dissocier les signes des fortes et faibles variations passées peut détecter une asymétrie perdue lorsqu'on compte seulement les hausses/baisses. Pas de pondération utilisant amplitude future; toutes les variations ont été observées avant la décision. 

- BTC/USD Bitstamp CSV épinglé a8f2da91cb00fce75117ba5bf000384f240abd56, lignes 1–3654 FNV 8bc16902c74ab2e0, amorce17, six fenêtres 2015–19/2020–21. Cible signe clôture t+1, aucune réserve.
- Classer les 16 derniers modules de log-retours (ties index ancien d'abord), signes −1/0/+1. H somme des 4 plus grands modules, L somme des 4 plus petits, M 8 centraux, S=H+L+M. TAIL-LOW=sign(H−L), TAIL-REST=sign(4H−S), BAG=sign(S). JOINT combine BAG/TAIL-LOW. ROT et REVERSE réaffectent les signes seulement, ordre des modules identique, BAG inchangé. LAG prend le contraste de la fenêtre précédente, BAG actuel. Tous conditionnés par signe actuel. LAST seul; 8 bras.
- Dictionnaires par classe équilibrée, masse uniforme totale 4, seuil >1/2, TRAIN croissant. BA, NLL, raw, R/H et bootstrap 1000 blocs 30 jours graine 20261228+année, borne 5% descriptive. 4096 fixtures : invariance croissante des modules, inversion des signes, masses conservées. Pas de choix après DEV.
- CPU <60s, code/agrégats seulement; aucune valeur prix, poids, prévision individuelle. TWIN non apparié, aucune promotion sans lot indépendant, réserve 2022–26 fermée.
