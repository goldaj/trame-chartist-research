# VALID · FORMCUBE-STOP : huit jours d’amorçage ne garantissent pas le même mot

Sur **933 repères horaires** répartis en 2017–21, on compare le mot du parseur continu à celui d’un parseur réinitialisé quelques heures ou jours avant le même point.

| Historique rejoué | Mots différents |
|---|---:|
| 12 h | 650 (69,67 %) |
| 24 h | 421 (45,12 %) |
| 48 h | 169 (18,11 %) |
| 96 h | 17 (1,82 %) |
| 192 h | 1 (0,11 %) |

À 192 h, la divergence restante est dans la durée, pas dans le type succès/échec. Il n’existe pas de longueur universelle : sur un flux tout « A », le parseur émet tous les trois pas, et deux initialisations décalées restent de phases différentes indéfiniment. La fixture vérifie cette conséquence sur 1 024 lettres. Pour qu’une reprise reproduise exactement un calcul continu, conserver l’état du fragment ouvert **et** le dernier mot avec ses horodatages ; à défaut, indiquer le redémarrage plutôt que prétendre que le découpage est le même.

Diagnostic de représentation, aucun label ni nouvel ajustement. Réserve fermée, deux lectures identiques. Reproduction : `PYTHONPATH=. python research/trame_parallel/valid_formstop_restart.py`.
