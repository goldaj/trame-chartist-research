# VALID · Même le meilleur seuil choisi après coup n’atteint pas 60 %

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

Sur 4 415 origines S2 2020, dont 1 094 désaccords admissibles, CUT fait 57,451 %. Une sélection par cas qui connaît les résultats monte à 68,499 %. Sur ce même lot, donner les résultats seulement pour choisir un seuil parmi tous ceux du classement déjà gelé donne les plafonds ci-dessous.

| Classement | Seuil causal 0,50 | Plafond du meilleur seuil rétrospectif | 95e centile du témoin à son meilleur seuil | Témoin ≥ observé |
|---|---:|---:|---:|---:|
| Contexte | 57.617 % | 57.813 % | 57.741 % | 1.90 % |
| EUR/USD signé | 57.461 % | 57.554 % | 57.722 % | 35.50 % |
| EUR/USD signé et amplitude | 57.309 % | 57.665 % | 57.704 % | 8.54 % |
| EUR/USD retardé | 57.456 % | 57.648 % | 57.726 % | 12.38 % |

**Changer le seuil ne franchit pas le plafond de ces classements.** Même choisi en voyant ce semestre, le seuil du meilleur classement reste à 57,813 %. Les mesures Forex ne font pas mieux que le contexte seul. Le 1,90 % empirique du meilleur contexte mesure un écart local par rapport aux rotations conditionnelles ; il n’est pas ajusté à l’ensemble de la campagne et ne prouve pas une réplication. Aucun seuil n’est adopté.

Il reste possible de changer de décision à chaque origine : la limitation du diagnostic porte sur l’ordre de priorité du routeur, pas sur la cadence de changement. Aucun transfert, prix, prévision par cas, ordre ou réserve. Pour reproduire : mêmes trois sources que dans [l’ajustement précédent](../20261214_valid_h1_censor_fx_router/REPORT.md).
