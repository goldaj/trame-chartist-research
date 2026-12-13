# D1 : l'ordre des durées n'aide pas, même à exposition appariée

[Protocole avant test](PROTOCOL.md) · [Code](check.py). Rejeu : préparer les deux caches épinglés, exécuter `python research/trame_parallel/valid_midnight_marker.py && python check.py` avec `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1`. Précontrôle UTC, fixture de non-équivalence de l'occupation, conservation des durées par signe et mutation des labels de score vérifiés.

| Bras sur 1 826 jours (1 706 ajustables) | Direction équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Marges et fragment ouvert | 54,241 % | 0,247741 | 12 / 17 |
| Ordre réel | 54,097 % | 0,247742 | 13 / 21 |
| Échange à occupation identique | 54,198 % | 0,247752 | 12 / 18 |

L'échange modifie au moins un champ d'ordre sur les **1 706** origines ajustables, sans déplacer l'occupation à la première moitié ni modifier le signe ou la longueur ouverte. Mais l'ordre réel n'inverse que 34 décisions par rapport à TWIN (13 gains et 21 pertes). Différence : −0,424 pt contre TWIN (IC95 mensuel [−1,089 ; +0,252]) et −0,102 pt contre le témoin [−0,365 ; +0,155]. Par rapport aux marges, −0,144 pt [−0,408 ; +0,121]. Ce témoin local n’est pas une permutation uniforme, ni une preuve que les expositions sont appariées à tout instant de la séance. Aucun bénéfice établi, pas de réajustement ni d’accès à la réserve.