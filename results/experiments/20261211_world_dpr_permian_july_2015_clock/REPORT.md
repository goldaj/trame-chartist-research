# WORLD — la publication du 13 juillet 2015 remplace la date imprimée dans le pilote

La table conserve sa date imprimée du 12 juillet. L’[avis officiel de l’EIA](https://www.eia.gov/about/new/?r=4140) donne le **13 juillet 2015** comme jour de publication, sans heure. Barrières corrigées : 14 juillet à 06 UTC en horaire et 15 juillet à 00 UTC en quotidien, puis offsets historiques identiques. Les variables de calendrier du TRAIN sont recalculées pour juillet et août. Rejouer l’horloge initiale reproduit exactement les chiffres d’origine.

| Variante, 24 annonces d'évaluation inchangées | Signe courant H+1 | Signe courant J+1 | Signe retardé J+1 |
|---|---:|---:|---:|
| Horloge initiale | 40,625 % | 62,143 % | 70,000 % |
| Disponibilité corrigée | 43,750 % | 58,571 % | 70,000 % |
| Correction avec retrait de juillet du TRAIN | 43,750 % | 55,000 % | 66,429 % |

Le signe H+1 corrigé fait exactement comme son calendrier. À J+1, le comparatif TWIN fait 56,429 % sur ces 24 annonces et le signe courant corrigé ne le devance pas de façon établie (IC [−15,625 ; +18,421] points). Sans juillet, il passe en dessous. Le score supérieur du retard décrit une information déjà connue, sur un sous-échantillon très petit ; ce n’est ni le seuil global de TRAME ni un effet de l’annonce. Prochaine réplication : 2019 avec la disponibilité corrigée et hyperparamètres fixes. Réserve fermée, doubles rejeux identiques. [Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Code](../../../research/trame_parallel/world_dpr_permian_july_2015_clock.py).
