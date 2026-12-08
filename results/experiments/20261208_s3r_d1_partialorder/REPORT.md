# D1-543 PARTIALORDER — un mot a-t-il plusieurs lectures valides ?

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/partialorder_d1.py)

La priorité entre deux phrases de quatre heures n'est imposée que si les deux critères (largeur et efficacité absolue) concordent. Les 24 permutations possibles sont vérifiées exactement, sans regarder la cible. Un ordre total en admet une, une antichaîne en admet 24. Le témoin interroge un autre rang sans toucher aux permissions ; le contrôle déterministe garde une seule lecture. Le test vérifie les fixtures et la garde temporelle.

**1 574 des 1 706** fenêtres ajustées (92,3 %) ont plusieurs lectures, médiane trois. Le candidat change 160 décisions sur 1 826 face au témoin.

| Bras | Précision équilibrée |
|---|---:|
| Toutes lectures | 53,046 % |
| Autre rang interrogé | 52,537 % |
| Une seule lecture | 52,377 % |
| Marges seules | 52,936 % |
| TWIN | 54,521 % |

Contre TWIN, −1,475 point, IC mensuel 95 % [−3,259 ; +0,273]. Le nombre de lectures est réel, mais la moyenne ne bat pas TWIN et le gain face à la lecture unique n'est pas établi. Brier 0,248083 contre 0,247736 TWIN. Deux replays exacts ; aucune réserve.
