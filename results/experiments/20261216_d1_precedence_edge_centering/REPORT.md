# D1 — Le centrage des bords fait disparaître le bon score de 2020

| Bras | 2020 direction | 2021 direction |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Coïncidence, sans ordre | 57,205 % | 51,738 % |
| Précédence brute | **59,121 %** | 52,421 % |
| Précédence centrée | 54,065 % | 52,675 % |
| Rotation centrée | 57,811 % | 51,471 % |
| Bords seuls | 55,118 % | 52,581 % |

Le centrage modifie le token sur **67/60** jours et fait perdre **5,056 points** sur 2020. Brier centré également sous TWIN sur les deux lots (0,243907 / 0,252528 contre 0,243257 / 0,249911). Réparations / dégradations : **27/39**, puis **28/39**. Le retrait du biais calculé sur les phases ne rend donc pas la méthode meilleure. La somme centrée égale zéro pour chacune des journées ; les scores bruts sont reproduits. Dans le cas k≤6 sur 24, la correction est trop petite pour inverser un signe brut affirmé : elle requalifie seulement des précédences nulles, ce qui change ensuite les fréquences apprises de tout l’alphabet.

Même support et informations disponibles après clôture, contrôle UTC passé, aucun accès à la réserve ni utilisation d’une nouvelle donnée CFE. Ne pas remplacer le token brut historique. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json) · [Biais de phase, test synthétique](../20261216_gram_phase_boundary_bias/REPORT.md).
