# J+1 : l'avantage de TWIN ne vient pas principalement des mouvements proches de zéro

[Protocole](PROTOCOL.md) · [Code](check.py). Les deux modèles de [l'ablation d'entrée](../20261212_d1_input_anchor_decomposition/REPORT.md) sont reproduits sur **1 826 jours** : TWIN **54,521 %**, marque lissée en entrée seule (R) **52,842 %**. La cible reste toujours la vraie clôture. L'amplitude du lendemain ne sert qu'à répartir les résultats après observation, jamais à choisir une prédiction.

| Amplitude absolue réalisée | Origines (hausses) | BA TWIN / R dans le groupe | Contribution à l'excès de TWIN sur 50 % | Contribution à TWIN−R |
|---|---:|---:|---:|---:|
| [0 ; 10) pb | 49 (23) | 50,59 / 46,49 % | +0,042 pt | +0,110 pt |
| [10 ; 50) pb | 254 (128) | 53,20 / 52,03 % | +0,508 pt | +0,153 pt |
| [50 ; 100) pb | 262 (130) | 51,85 / 53,76 % | +0,356 pt | −0,280 pt |
| ≥100 pb | 1 261 (702) | 55,35 / 52,89 % | **+3,614 pt** | **+1,695 pt** |

Les contributions utilisent les dénominateurs de classe **sur toute la cohorte**, pas la moyenne brute des BA de tranches. Les jours ≥100 pb représentent 69,06 % des cas et **79,95 % de l'excès total de BA sur 50 %**. Leur contribution à l'écart de TWIN face au lissage est +1,695 pt [IC mensuel 95 % **+0,345 ; +3,192**] ; en-dessous de 100 pb, −0,017 pt [**−0,854 ; +0,821**]. Ainsi le lissage ne perd pas seulement parce qu'il brouille de petits mouvements ; ce résultat rétrospectif n'identifie aucun mécanisme causal et ne permet pas de reconnaître ces jours à l'avance. BA et seuil officiel inchangés.

Rejeu : même [lecteur TWIN](../20261212_valid_twin_reference_replay/check.py), `twin_input.py` sur PYTHONPATH avec la racine du cache, `python check.py`, un fil CPU. Les contributions s'additionnent exactement aux deux deltas publiés. Aucun cas individuel, nouvel ajustement candidat, accès réservé ni action marché.