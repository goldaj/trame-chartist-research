# J+1 — Découper la journée en phrases nouvelles n’améliore pas TWIN

Une grammaire LZ78 parcourt les 24 corps H+1 disponibles à la clôture du jour et ouvre une phrase nouvelle dès que la suite n’existe pas encore dans son dictionnaire du jour. Le témoin en ordre inversé a exactement les mêmes 24 états et le même nombre de traits. Le témoin histogramme n’utilise aucun ordre.

| Période | Jours évalués | TWIN | Histogramme | Phrases en ordre | Phrases en ordre inversé |
|---|---:|---:|---:|---:|---:|
| 2018–19 | 730 | 51,32 % | 50,10 % | 49,49 % | 46,49 % |
| 2020–21 | 731 | 56,32 % | 46,62 % | 48,12 % | 49,96 % |

Précision équilibrée. Le gain face à la lecture inversée change de signe (+3,00 puis −1,84 points) et reste incertain chaque fois. Face à TWIN, la perte récente est de **−8,20 points** (IC95 % par mois [−12,67 ; −3,88]). La perte de Brier n’est pas compensée sur la cohorte récente (0,25298 contre 0,24658 pour le score natif de TWIN). Les 24 clôtures sont vérifiées par jour, le dernier fragment est codé sans attendre le jour suivant et la normalisation se fait sur 345 journées admissibles de TRAIN par période.

Ne pas promouvoir ces seuls traits de segmentation. La démarche sépare l’effet de l’ordre de celui du simple histogramme ; elle ne conclut rien sur une compression plus riche ni sur d’autres alphabets. Pas de réserve ouverte, ni de conclusion financière. [Protocole avant fit](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json), script parent épinglé par empreinte.
