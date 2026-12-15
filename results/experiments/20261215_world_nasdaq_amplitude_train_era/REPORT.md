# WORLD : les 60 % locaux sur Nasdaq dépendent du choix de l'époque d'apprentissage

Même cible Nasdaq Composite, même archive et même modèle que le [pilote précédent](../20261215_world_nasdaq_amplitude_weights/REPORT.md), deux apprentissages de 1 200 séances exactement (février 2005–décembre 2009, février 2014–novembre 2018), sans usages des étiquettes de test pour entraîner les candidats. L'écart mélange changement d'époque et proximité de la prévision : ce n'est pas un effet pur de longueur.

| TRAIN | Test | Uniforme | Gros mouvements | Petits mouvements | Témoin |
|---|---|---:|---:|---:|---:|
| Ancien | 2019 | 49,212 % | 52,300 % | 48,527 % | 50,452 % |
| Ancien | 2020 | **60,748 %** | 60,546 % | 59,358 % | 60,344 % |
| Ancien | 2021 | 53,987 % | 53,086 % | 52,894 % | 53,287 % |
| Ancien | 2019–21 | 54,011 % | 54,697 % | 52,856 % | 53,914 % |
| Récent | 2019 | 50,265 % | 51,467 % | 50,821 % | 48,805 % |
| Récent | 2020 | 49,874 % | 48,948 % | 42,954 % | 41,803 % |
| Récent | 2021 | 51,917 % | 51,332 % | 52,367 % | 48,409 % |
| Récent | 2019–21 | 51,065 % | 51,122 % | 48,907 % | 46,985 % |

L'ampleur de l'écart de **10,87 points** entre bases 2020 à même nombre de séances d'entraînement invalide l'interprétation « gros mouvements → 60 % ». Le modèle ancien non pondéré dépasse même sa variante pondérée en 2020 ; ce comportement n'est pas stable sur les autres années. Test plus long post-TRAIN ancien 2010–18 (2 264 séances) : 50,392 % avec gros mouvements contre 49,787 % uniforme, intervalle d'écart [−0,317 ; +1,522] point. Cette analyse reste exploratoire, concerne le Nasdaq et ne confirme pas le seuil TRAME BTC. Réserve fermée. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-Nasdaq-poids/check.py> <archive-Nasdaq-pré2022>`.