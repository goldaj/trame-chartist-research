# J+1 — Le biais par contexte ne bat pas TWIN malgré la bonne attribution

Retours rattachés à la prévision d’origine, catégories définies en 2019, même fenêtre de 90 jours et quatre pseudo-cas nuls pour éviter des corrections trop fortes. Deux lots : 366 jours de 2020 et 365 jours de 2021.

| Variante | Direction 2020 | Direction 2021 | Brier 2020 / 2021 |
|---|---:|---:|---:|
| TWIN | **56,65 %** | **55,70 %** | **0,24326 / 0,24991** |
| Correction globale en ligne | 52,27 % | 51,67 % | 0,24439 / 0,25286 |
| Six cellules figées | 50,89 % | 51,83 % | 0,26650 / 0,25273 |
| Six cellules actualisées au bon contexte | 51,25 % | 50,91 % | 0,25542 / 0,25801 |
| Témoin négatif : contexte à la réception | 50,75 % | 48,63 % | 0,26139 / 0,29864 |

Attribuer au bon contexte évite 269 puis 287 affectations différentes sur les 366 puis 364 retours observables, sans produire de gain contre TWIN. La version contextualisée en ligne entraîne **36 réparations et 53 dégradations** en 2020, puis **45 et 62** en 2021. Le Brier est moins bon que TWIN sur les deux lots, avec des intervalles mensuels appariés entièrement du mauvais côté. Le témoin à la réception n’est pas un expert et n’entre pas dans le menu oracle ; contrairement au test H+1, il ne correspond pas exactement à l’opposé de TWIN. Noter que ces résultats portent sur une **correction de biais par marge**, non sur toutes les façons d’apprendre du prochain token.

Précontrôle UTC et mutation de réponse future réussis. Pas de choix après mesure, réserve fermée. Rejeu un fil sous verrou D1, depuis les packs : `python check.py parent.py`, avec le [parent H1 épinglé](../20261215_h1_prequential_margin_context_seal/check.py). [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
