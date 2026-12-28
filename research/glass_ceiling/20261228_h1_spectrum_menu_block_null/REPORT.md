# Diagnostic conjoint : multiplicité du spectre H+1

Rejeu exact des huit fits existants, 8 750 TRAIN, 1 454 + 1 454 DEV. Delta JOINT reproduit à 10⁻¹² près. 10 000 tirages de signes communs aux sept alternatives pour chaque taille de bloc et fenêtre, 40 000 vérifications de duplication du maximum. Deux sorties identiques, SHA-256 `8e1b2605f9485f9a349988ba821e41716514a4d7b0936e6f30d6911f4c10a0cd`. [Protocole avant résultat](PROTOCOL.md), [code](run.py), [agrégats](metrics.json).

Statistique = maximum sur les sept bras du minimum des deux gains BA appariés par rapport à LAST. Le maximum observé est JOINT, min +0,655 point (gains +1,064 et +0,655). On utilise signes aléatoires communs par bloc de contribution des bras, indépendamment dans les deux fenêtres. Sous le témoin symétrique conditionnel :

| Bloc | Nombre de blocs par fenêtre | Obs (pp) | Médiane nulle (pp) | P95 nulle (pp) | Max-min ≥ obs |
|---|---:|---:|---:|---:|---:|
| 24 h | 61/61 | 0,655 | 0,196 | 1,200 | 18,770 % |
| 168 h | 9/9 | 0,655 | 0,223 | 1,024 | 17,650 % |

La fréquence de résultat au moins aussi élevé atteint 18,77 % en 24h et 17,65 % en 168h. Même JOINT isolé atteint 7,68 % / 5,23 %, sous l'hypothèse choisie. Rien de cela n'est une p-value de découverte garantie, les blocs et variantes ne sont pas prouvés échangeables, peu de blocs de semaine ; on n'a pas tenu compte des centaines d'autres expériences. Le test met l'amélioration nominale en perspective et ne démontre aucun transport indépendant. Pas de nouvel ajustement méthodologique, aucune promotion ni seuil recalibré. Vecteurs bruts non publiés, réserve fermée.
