# H+1 · L’ordre réel des corps n’aide pas face à la rotation témoin

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). La rotation maintient le contenu de dix bougies closes mais déplace la première frontière globale à écart strict sur **2 388/2 648** émissions communes en 2020, et **2 447/2 698** en 2021. Elle change aussi le signe émis sur 948 et 1 062 cas. Le repère CUT est conservé hors émissions communes.

| BA par année | 2020 (8 760 h) | 2021 (8 759 h) |
|---|---:|---:|
| CUT local | **56,819 %** | **53,813 %** |
| Ordre réel | 56,763 % | 53,778 % |
| Rotation fixe | 56,807 % | 53,780 % |
| Signe de la somme des corps | 56,774 % | 53,700 % |

TRAIN commun : 6 441 émissions. L’ordre réel corrige 26 puis 24 décisions mais en dégrade 31 puis 27. Scores très proches et bornes mensuelles basses des gains toutes négatives. La rotation perturbe les jonctions et change la fréquence brute d’émission ; la comparaison de score garde donc le même ensemble d’activation. Les frontières sont sensibles à l’ordre, mais **le signe qu’elles émettent n’apporte pas de valeur directionnelle démontrée**. Cela n’exclut pas un décodeur différent ; aucun ajustement supplémentaire sur ce lot.

[Garde horloge H+1](../../../research/trame_parallel/gram_h1_origin_timestamp_guard.py) et tests de préfixes exécutés avant fit ; la fenêtre du parseur se termine dix minutes avant l’origine. Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 CUT_NPZ`. Aucun prix, prévision par cas ni accès à la réserve.
