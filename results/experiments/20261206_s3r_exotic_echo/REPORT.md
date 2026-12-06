# Cycle 07 · ECHO : innovations hors pli chronologique

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/783a69d76807efbf0fc824c43da3f9c9ba3c492e/research/s3r_exotic/PROTOCOL_07_ECHO.md). Même MONITOR H1 (17 520 heures) ; 6 000 heures d'entraînement initiales réservées à la chauffe de l'encodeur, donc 54 779 lignes pour chacun des décodeurs. Les ajustements AR successifs sont strictement antérieurs aux fenêtres qu'ils encodent, avec l’embargo documenté de 21 h ; un seul ajustement TRAIN applique ses coefficients à tout MONITOR.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 52,96 % | 0,249194 |
| ORBIT-4 réajusté sur TRAIN commun | 54,30 % | 0,247507 |
| Descripteurs des retours seuls | 53,29 % | 0,248645 |
| ECHO-16 | 53,20 % | 0,248628 |
| ORBIT + descripteurs des retours | 54,00 % | 0,247960 |
| ORBIT + ECHO (primaire) | 54,17 % | 0,247947 |
| ORBIT + ECHO, coefficients AR inversés | 54,17 % | 0,247947 |

ECHO apporte +0,17 pp au témoin à champs égaux qui utilise les rendements (IC apparié mensuel 95 % [0,06 ; 0,27]), mais perd 0,13 pp contre ORBIT-4 seul (IC [−0,57 ; +0,28]). Le filtre inversé donne le même point arrondi malgré des probabilités qui diffèrent : ce contrôle ne permet pas de créditer la direction temporelle du filtre. Candidat non promu. Le 54,30 % du témoin est le même encodeur ajusté sur un TRAIN raccourci, pas une nouvelle grammaire.

Reproduction : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.echo --out exotic07`. Python 3.12.16 / NumPy 2.3.5. Cas et agrégats reproduits octet pour octet après correction purement technique du type des compteurs JSON. Contrôles de dates/embargo, mutation des entrées futures, et système AR synthétique sans résidu. [Empreintes et plis](metrics.json). Cas bruts hors Git ; aucune donnée réservée ouverte.

**Suite** : signatures tronquées (temps, retour et volume relatif fermé), contrôle sans termes d'ordre et décodeur plus riche à comparer à capacité appariée.
