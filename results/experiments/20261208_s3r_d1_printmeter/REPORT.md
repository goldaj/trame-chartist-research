# D1-530 · PRINTMETER

La taille habituelle des échanges ETH/BTC choisit avant la lecture une horloge BTC/USDT au volume ou au nombre d’échanges. Seuil basé sur la fenêtre déjà écoulée : une sous-phrase se ferme en atteignant la moitié du total passé. Le corps Bitstamp ne déclenche pas la coupure ; on en résume les efficacités de chaque côté. 588 jours ajustés : 346 seuils volume choisis, 582 clôtures, 141 limites et 16 décisions différentes du témoin au choix ETH plus ancien.

**54,250 % global contre 54,521 % TWIN**. Sur les mêmes 588 jours : 55,067 % vs 55,942 % TWIN, 54,724 % horloge volume seule, 54,193 % nombre seul et 53,663 % horloge de choix retardée. L’avance face au choix retardé est +1,404 point (IC95 [+0,353 ; +2,387], borne corrigée +0,154), mais **ni le repère ni les deux horloges fixes ne sont battus de manière établie**. Le modèle au nombre seul a un meilleur Brier sur le support. Les fenêtres sont toutes closes, pas de prétention à une latence attestée.

Deux replays identiques et causalité passée ; prix et prédictions par cas privés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.printmeter_d1 daily530/a` après H1-601. Réserve fermée. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/printmeter_d1.py)
