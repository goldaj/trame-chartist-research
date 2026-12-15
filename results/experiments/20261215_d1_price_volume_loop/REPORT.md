# D1 — La boucle prix-volume ne bat pas TWIN

Comparer les mêmes **730 puis 731 jours**, contexte complet partout, entraînements de 345 jours et garde d’une heure. Les trois contributions à l’aire orientée ajoutent l’ordre relatif prix-volume au tronc. Le témoin retourne les volumes dans la journée, sans déplacer les prix ni changer la quantité totale.

| Précision équilibrée | 2018–19 | 2020–21 |
|---|---:|---:|
| TWIN | 51,32 % | 56,32 % |
| Tronc agrégé | 49,04 % | 53,42 % |
| Boucle avec volumes chronologiques | 49,62 % | 53,99 % |
| Boucle avec volumes retournés | 48,63 % | 56,50 % |

La boucle chronologique ajoute environ +0,58 point au tronc sur chaque lot, mais ses intervalles appariés recouvrent zéro, son Brier est moins bon et elle ne bat pas TWIN. Sur le lot récent, elle perd 2,51 points face au témoin à volumes retournés (IC 95 % [−5,27 ; −0,0053]). Celui-ci est un contrôle négatif, pas un candidat retenu : son léger dépassement de TWIN sur ce lot n’est pas une preuve. Fixture et invariants d’horloge validés. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
