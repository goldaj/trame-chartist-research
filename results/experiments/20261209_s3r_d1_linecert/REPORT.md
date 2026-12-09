# D1-768 · LINECERT

Une clause se ferme au premier instant où **aucune droite** ne peut traverser toutes les plages des bougies déjà closes. Trois bougies suffisent à certifier la contradiction. Cette frontière est distincte d'un franchissement ou d'une ligne de tendance choisie d'avance. Le diagnostic sans labels retrouve, sur 730 jours 2013–14, **95 coupes avec les mèches, 174 avec les corps, 101 à largeur identique mais recentrées**. Les deux vérifications géométriques concordent sur les préfixes du diagnostic.

| Même support de 1 825 jours | Fermetures | Temps de détection moyen | Direction équilibrée, TRAIN long |
|---|---:|---:|---:|
| TWIN | — | — | 54,495 % |
| Vraies plages M1 et certificat | 1 825 | 6,82 min | **52,079 %** |
| Mêmes frontières M1, certificat masqué | 1 825 | 6,82 min | 54,241 % |
| M1, largeur identique recentrée | 1 825 | 5,67 min | 53,300 % |
| Vraies plages M5 et certificat | 1 612 | 38,64 min | 52,952 % |

Sur le support commun, le certificat M1 à TRAIN long perd **2,417 points** contre TWIN (IC 95 % par blocs mois [−3,885 ; −1,020]) et **2,162 points** contre les mêmes coupes sans le certificat (IC [−3,730 ; −0,710]). C'est donc le contenu supplémentaire qui pénalise le pilote à frontières identiques, et pas seulement leur calendrier. TRAIN 2013–16 (1 414 jours) est moins bon ici que TRAIN 2015–16 (707 jours, **54,275 %** pour les vraies plages M1 avec certificat). Le score complet avec TWIN inchangé sur le jour hors support est 52,105 % contre 54,521 %. Ni effet général du recul d'entraînement ni gain vers l'objectif de 70 % ne s'en déduisent.

Les barres sans transaction conservent leur place dans le temps sans contraindre une droite. Les intervalles n'indiquent ni l'ordre intrabougie, ni qu'une droite a été réellement suivie. [Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/linecert_d1_768.py). Deux relectures identiques, agrégats et sorties privées. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/linecert_d1_768.py local_linecert
```
