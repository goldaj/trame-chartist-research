# D1 · Le dictionnaire de la veille compresse, sans mieux prédire

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Le dictionnaire de sous-chaînes est gelé à l’ouverture ; le découpage du jour n’est publié qu’une fois celui-ci achevé. Tests de reconstruction, d’échappement, collision à transitions égales, causalité de préfixe et minuit UTC réussis. Le témoin uniforme change les mots de référence sur 1 826/1 826 jours, et les champs sur **1 656/1 826 jours**, tout en préservant le lexique à deux lettres.

| Bras sur 1 826 dates | Précision équilibrée | Brier | Réparées / ajoutées | Nb de tokens / nb de lettres, moyen |
|---|---:|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — | — |
| Dictionnaire réel jusqu’à 6 lettres | 53,078 % | 0,248055 | 95 / 129 | 24,67 % |
| Dictionnaire réarrangé, transitions identiques | 52,570 % | 0,248009 | 71 / 112 | 24,56 % |
| Réel, deux lettres au plus | 53,121 % | 0,247937 | 31 / 61 | 50,27 % |

Réel 6 − TWIN : **−1,442 point** (IC blocs [−3,361 ; +0,398]). Réel 6 − témoin réarrangé : **+0,508 point** [−1,097 ; +2,251]. Les motifs longs compressent environ deux fois plus que le vocabulaire court, mais le témoin le fait aussi et aucun bras ne bat TWIN. Il ne faut pas prendre la longueur du code pour une preuve de capacité directionnelle. Aucun prix ou cas publié, réserve fermée.
