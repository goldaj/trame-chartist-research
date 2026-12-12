# J+1 : deux variantes faibles corrigent des erreurs différentes, sans routeur validé

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu exact des deux bras gelés à 53,648 % et 53,504 %, vs TWIN 54,521 %, sur **1 826 jours**. Le nouveau calcul compare l'identité des changements, non deux pourcentages seuls.

| Changements contre TWIN | Total | Corrections | Nouvelles erreurs |
|---|---:|---:|---:|
| Phase des lobes | 249 | 117 | 132 |
| Marque d'entrée séparée | 190 | 86 | 104 |
| L'un ou l'autre | 375 | 173 | 202 |
| Les deux ensemble | 64 | 30 | 34 |

Le choix parfait après lecture des labels pourrait donner **64,004 %**, contre 43,359 % si l'on choisissait seulement leurs dommages. Aucun des deux chiffres n'est une prévision, ni un nouveau plafond de l'ancien pool. Le seul routeur effectivement testé ici, changer **seulement** quand les deux contredisent TWIN, donne **54,309 %**, écart −0,212 point, IC mensuel 95 % **[−1,042 ; +0,592]**. L'intersection concentre 30 corrections mais aussi 34 erreurs nouvelles. Le désaccord est abondant ; ce qui manque est un moyen fiable d'identifier son utilité avant clôture. Ce résultat décourage le simple vote, pas tout mécanisme de sélection.

Rejeu avec le [lecteur TWIN](../20261212_valid_twin_reference_replay/check.py) renommé `twin_input.py`, chemins de recherche sur PYTHONPATH, cache BTC épinglé, un fil CPU, `python check.py`. Ni données de réserve ni décisions par origine publiées. Aucun candidat promu.