# D1-70 · CONTREPOINT

**Le désaccord des deux lectures ne relève pas la précision directionnelle.** Sur 1 826 jours, lire l’opposition entre le signe majoritaire des variations et le rang du dernier prix donne **53,35 % contre 54,52 %** pour TWIN (−1,17 point ; IC apparié mensuel 95 % [−2,50 ; +0,16]). Mélanger l’ordre de la deuxième voix ne dégrade pas le résultat : ce témoin atteint 54,15 %.

| Version | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN seul | 54,52 % | 0,247736 |
| TWIN + contrepoint aligné | 53,35 % | 0,247479 |
| TWIN + une voix décalée dans chaque demi-journée | 54,15 % | 0,247733 |
| TWIN + résumés séparés des deux voix | 52,55 % | 0,247706 |

Les deux lectures s'opposent dans **2 689 blocs sur 14 608 (18,4 %)**, touchant **1 482 jours sur 1 826 (81,2 %)**. Le Brier est ponctuellement inférieur de 0,000256, sans estimation d'incertitude sur ce contraste et sans gain directionnel. Il n'y a pas de raison de promouvoir l'encodage. La rotation conserve les marges par demi-journée et ne lit aucune heure au-delà du point de prévision, mais elle n'est pas une simulation en temps réel des échanges à l'intérieur de cette journée.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_70_COUNTERPOINT.md) · [Code](../../../research/s3r_d1/counterpoint.py) · [Mesures](metrics.json). Fixtures d’alignement, neutralité d'un signe plat, échelle et causalité passées. TWIN et le replay reproduits exactement. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.counterpoint --out daily70`. Réserves intactes.
