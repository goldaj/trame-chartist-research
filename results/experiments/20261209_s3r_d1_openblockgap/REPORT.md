# D1-665 · OPENBLOCKGAP — lire une attente de bloc encore ouverte

**54,655 % contre 57,911 % pour TWIN sur les mêmes 384 jours**, écart −3,256 points, intervalle par mois [−6,265 ; −0,028]. Le témoin qui reporte le dernier délai terminé donne 55,900 %, les marges seules 55,420 %. Sur la cohorte complète de 1 826 origines, repli inclus : 53,834 % contre 54,521 %, 23 corrections et 36 dégradations ; Brier 0,247713 contre 0,247736. Aucun avantage directionnel.

L'âge courant est comparé aux 48 intervalles complets précédents : on décrit à quel point cette attente est inhabituelle, sans lui attribuer la date de réception du prochain bloc. Il s'agit des horaires d'un seul observateur, avec une heure de marge ; 495 jours couverts et 384 ajustés (13 mois et 29 époques). Le témoin, construit avec un délai déjà terminé, change les colonnes sur ces 384 jours et 31 décisions face au candidat. Les 1 442 autres origines restent à TWIN.

[Protocole](PROTOCOL.md), [agrégats et empreintes](metrics.json), [outil](../../../research/token_grammar/openblockgap_d1_665.py). Deux replays exacts ; aucune réserve ouverte. Commande : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/openblockgap_d1_665.py --out daily665/a --cache exotic393/private/tape.csv`.
