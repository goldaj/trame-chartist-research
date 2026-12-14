# Réentrée H+1 : le contenu ne suffit pas à masque égal

TRAIN 2016, 2 735/8 782 heures actives ; MONITOR 2021, 4 058/8 758. Cible M1 et référence CUT concordantes pour chaque heure. Hors masque CUT est conservé à l’identique.

| Bras sur la cohorte entière | BA | Réparations CUT | Dégradations CUT |
|---|---:|---:|---:|
| CUT local | 53,808 % | — | — |
| Prix seul au même masque | 53,387 % | 359 | 397 |
| Polarité et minute de réentrée | 53,396 % | 364 | 401 |
| Témoin côté et minute du dernier extrême | 53,353 % | 355 | 396 |

Le contenu de la réentrée n’ajoute que **+0,043 point** face au témoin à deux champs (24 changements : 14 réparations, 10 dégradations ; IC95 % [−0,072 ; +0,170] point) et **+0,009 point** face au prix au même masque. Aucun des bras ne bat CUT. Le plafond rétrospectif de 75,31 % mesurait la couverture d’erreurs, pas un score atteignable par cette règle. M1 fournit une information de chemin vérifiable mais cette tête ne l’exploite pas mieux que les résumés. Pas de nouveau seuil, réserve 2022–2026 fermée.

[Protocole](PROTOCOL.md) · [Code](h1_reentry_content_at_equal_mask.py) · [Mesures](metrics.json).