# H+1 · Trois pistes couvrent-elles les mêmes erreurs de CUT ?

Sur les **8 760 heures de 2021**, CUT **53,807 %**. À la faible marge (786 erreurs sur 1 640 heures) le calendrier TIC et la présence du motif de flux ETHBTC ajoutent **747 erreurs jusque-là non couvertes** sur 1 624 heures. L'ensemble touche **1 533 erreurs** sur **3 264** heures. Il affiche un **plafond théorique de 71,315 %**, à condition de corriger toutes ces erreurs sans créer une seule nouvelle. Ce n'est pas une précision mesurée : le placebo de +7 jours atteint même **71,658 %** d'enveloppe (1 564 erreurs sur 3 306 heures). Les sources réelles couvrent d'autres dates, mais ne permettent pas par ce calcul de distinguer les bonnes et les mauvaises inversions.

| Masque autorisant une correction | Couverture | Plafond sans dommage | Part du plafond utile nécessaire pour 60 % |
|---|---:|---:|---:|
| Faible marge CUT | 1 640 h | 62,774 % | 69,06 % |
| Calendrier TIC | 864 h | 58,703 % | impossible seul |
| Absorption ETHBTC | 1 286 h | 60,440 % | 93,36 % |
| Union des trois | 3 264 h | 71,315 % | 35,37 % |
| TIC et ETHBTC simultanément | 120 h | 54,528 % | impossible seul |

Utiliser l'union et non l'intersection si l'objectif est seulement d'élargir la recherche d'erreurs ; surtout ne pas inverser à l'aveugle. Sur l'union il reste **1 731 bonnes décisions** qu'une inversion aveugle abîmerait. Le placebo est un contrôle descriptif et légèrement plus large, pas un test de qualité au même support. Une analyse prédictive devra vérifier le choix directionnel au sein de chaque masque contre un témoin exactement sur ces mêmes dates (pas comparer deux plafonds).

Sources et hashes gelés, sept lignes ETHBTC incomplètes exclues, deux relectures identiques. `OPENBLAS_NUM_THREADS=1 python run.py dossier_archives_ETHBTC archive_cut.npz index_tic.json` (NumPy). Aucune entrée 2022–26 ni ajustement ne sont requis. [Protocole](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json).