# J+1 · Différence entre observer 60 % et pouvoir le confirmer

La série gelée contient **1 826 jours**, TWIN **54,521 %**. Les facteurs de variance mesurés sont **0,904–0,905** pour blocs 7 jours (deux ancrages), **0,734–0,927** à 28 jours et **0,643–0,819** à 56. Ces facteurs inférieurs à un sont une mesure descriptive sur un historique fixe, pas la preuve que les jours futurs seront anticorrélés. À 56 jours il n'y a que 32 blocs complets ; déplacer leur point de départ modifie nettement le résultat.

| BA réellement atteinte, hypothèse uniquement | Jours IID | Blocs 7 j, deux ancrages | Blocs 28 j, deux ancrages | Blocs 56 j, deux ancrages |
|---|---:|---:|---:|---:|
| 61 % | 15 315 | 13 846–13 867 | 11 256–14 224 | 9 856–12 544 |
| 62 % | 3 829 | 3 465–3 472 | 2 828–3 556 | 2 464–3 136 |
| 63 % | 1 702 | 1 540–1 547 | 1 260–1 596 | 1 120–1 400 |

Ces durées correspondent à une puissance indicative de 80 % pour une borne unilatérale de 95 % à **60 %**, si la variabilité future est celle de TWIN et si les blocs sont indépendants. Hypothèses non établies, surtout pour ces horizons très longs. Avec 336 jours, il faudrait mesurer environ **63,6–64,3 %** pour passer le seuil normal indicatif selon la taille de bloc et l'ancrage (moins de 20 blocs longs, donc approximations fragiles). Ce n'est pas une prédiction ni une demande de poursuivre dix ans. Le résultat motive de suivre aussi, en phase exploratoire, l'écart apparié face à TWIN et son transfert avant une campagne de confirmation ; ce critère distinct ne remplace jamais le seuil final.

Précontrôle UTC sur trois cas, empreinte et deux sorties identiques. Calibration de scénarios seulement ; aucun modèle ajouté et aucune réserve ouverte. `OPENBLAS_NUM_THREADS=1 python run.py archive_twin.npz` (NumPy). [Protocole](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json).