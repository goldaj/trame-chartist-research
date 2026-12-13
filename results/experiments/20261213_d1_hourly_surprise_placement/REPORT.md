# D1 : les surprises horaires passées ne battent pas TWIN

[Protocole avant essai](PROTOCOL.md) · [Code](check.py). Rejeu : préparer CUT et TWIN épinglés, exécuter `python research/trame_parallel/valid_midnight_marker.py && python check.py` avec `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1`. À chaque origine, toutes les réponses H1 lues précèdent celle-ci d'au moins une heure ; précontrôle UTC, support et mutation des labels D1 de score vérifiés.

| Bras sur 1 826 jours (1 704 ajustables) | Direction équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Moyennes H1 des réponses et probabilités | 53,834 % | 0,247849 | 36 / 51 |
| Position et signe des deux surprises horaires | 53,512 % | 0,247943 | 59 / 78 |
| Les mêmes champs, prévisions H1 désalignées | 53,207 % | 0,247998 | 67 / 92 |

Le témoin change au moins un champ sur 1 568 jours, les deux sur 804. Réel −TWIN **−1,009 pt** (IC95 mensuel [−2,236 ; +0,450]), −marges **−0,322 pt** [−1,240 ; +0,714] et −témoin **+0,305 pt** [−0,583 ; +1,321]. Le témoin préserve les valeurs de prévision, pas leur distribution conditionnelle par résultat horaire ; les marges du modèle restent, elles, strictement identiques. Ni signal ajouté ni avantage de l'emplacement établis. Ce test n'aborde pas les modèles horaires plus informatifs ou fenêtres d’une autre durée. Réserve fermée.