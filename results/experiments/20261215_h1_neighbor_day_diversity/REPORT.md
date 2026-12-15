# H1 : étaler les analogues sur 24 jours ne suffit pas

Dans le [décodeur à 24 plus proches voisins](../20261215_h1_recurrence_neighbor_decoder/REPORT.md), les 24 voisins ne représentent jamais 24 jours distincts : médiane **13 jours**, déciles 9 et 17 sur 17 520 origines de test. Sélectionner la meilleure heure de chaque jour avant de retenir 24 voisins impose 24 jours UTC distincts, à même nombre de réponses dans la moyenne. Cela ne garantit pas que leurs fenêtres soient indépendantes : les trajets se recouvrent encore.

| Variante | 2020 | 2021 | Total |
|---|---:|---:|---:|
| CUT local | 56,830 % | 53,807 % | 55,308 % |
| Voisins sans limite de jour | 55,494 % | 52,997 % | 54,235 % |
| Un voisin par jour, aligné | 55,561 % | 53,440 % | 54,487 % |
| Un voisin par jour, phase tournée | 55,550 % | 53,489 % | 54,511 % |

L’aligné avec limite passe 2 893 décisions différentes et gagne +0,252 point face aux voisins libres, mais l’IC mensuel apparié [−0,232 ; +0,763] contient zéro. Il reste sous CUT (IC [−1,395 ; −0,206], 1 525 corrections / 1 663 dégradations ; Brier 0,248188 vs 0,246232). Le témoin à phase tournée fait légèrement mieux malgré 4 268 décisions différentes : pas de preuve que le rythme original ou la seule réduction des répétitions de jour améliore suffisamment la prévision.

[Protocole](PROTOCOL.md), [code de replay](check.py), [métriques](metrics.json). Voisins entraînés exclusivement avant 2020, identifiants de jour UTC, égalités résolues chronologiquement, garde t−2h, même seuil natif. Rejouer depuis le même dossier H1 gelé : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py`. Pas de sortie par cas ni de réserve ouverte.
