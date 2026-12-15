# WORLD : l’écart or–argent retardé ne prédit pas mieux GLD

GLD reste la cible native de la prochaine séance. SLV est un NAV officiel, pas la clôture native de l'ETF argent ; toutes les valeurs SLV utilisées précèdent d'au moins une séance les origines GLD. Sans heure de réception du NAV, il s'agit d'une marge par date, pas d'une certification de réception. 3 951 dates communes en archive, 3 816 origines admissibles après contrôles de continuité et d'historique. Contrôle de troncature réussi.

| BA | 2020 (253) | 2021 (252) |
|---|---:|---:|
| GLD seul | 48,667 % | 49,606 % |
| + SLV NAV retardé | 47,280 % | 49,219 % |
| + écart or–argent à date appariée | 49,058 % | 49,613 % |
| + même écart, retard supplémentaire de cinq séances | 49,629 % | 50,406 % |

Le contraste apparié ajoute +0,390/+0,006 point au modèle simple, avec intervalles [−3,285 ; +4,249] et [−1,145 ; +1,129]. Réparations/dégradations 12/13 et 1/1 : l'amélioration de BA, faible, tient à la pondération par classe. Brier se dégrade les deux années ; le contrôle décalé bat le candidat mais pas de manière convaincante contre le simple. Ne pas traiter cet écart comme un substitut horodaté à la clôture de l'argent. Réserve intacte ; aucun prix ou résultat par cas distribué. [Protocole](PROTOCOL.md), [métriques](metrics.json). Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <lecteur-SLV> <archive-SLV> <archive-GLD-pré2022>`.