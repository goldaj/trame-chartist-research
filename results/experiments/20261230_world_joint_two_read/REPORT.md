# WORLD D1 · Budget de deux lectures synchronisées

**Non promu.** L'alignement des deux lectures d'amplitude entre cible et médiane des pairs ne fournit aucun signal robuste. Les trois plafonds soutenus supérieurs à 60 % appartiennent à d'autres actifs et à une fenêtre ancienne ; le plus élevé est un contrôle qui désaligne les dates.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](results.json) · [Parent](../20261230_world_boundary_amplitude_contrast/REPORT.md). Préenregistrement `bb3d7e7183e49333dd3d9a9d13b9cd710e8f8e2f`, code vérifié avant calcul. 24/24 BA LAST/COUNT/RES-Q exactes, 64 objets neufs dont témoins, 88 évaluations/rejeux ; 16 SHA, calendrier exact, 148 dates TRAIN, 6 561 mots synthétiques, 188 préfixes. Deux exécutions identiques bit à bit (2,726 / 3,345 s, SHA-256 `a344e6656848b688e0e0545e0551284a56e0ecf94ee6b95a822b930059debbc8`, Python 3.12.16/NumPy 2.3.5, 1 CPU). Les amplitudes des médianes sont des valeurs agrégées, le budget ne compte pas les données natives des trois marchés.

## BTC récent (2020–21)

| Bras | BA % | Borne gain LAST (pt) | Borne gain COUNT (pt) | Soutien /731 | Plafond soutenu % |
|---|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — |
| COUNT | 57,365 | — | — | — | — |
| RES-Q | 57,362 | 0,000 | -2,303 | 731 | 57,362 |
| OWN-OPP | 54,745 | -5,613 | -5,963 | 501 | 57,362 |
| PEER-SYNC | 53,103 | -7,636 | -7,408 | 660 | 57,362 |
| DIFF-SYNC | 57,362 | 0,000 | -2,303 | 606 | 57,362 |
| DIFF-ASYNC | 57,362 | 0,000 | -2,303 | 572 | 57,362 |
| DIFF-SAME | 57,362 | 0,000 | -2,303 | 599 | 57,601 |
| DIFF-FIX4 | 55,775 | -3,459 | -4,331 | 607 | 57,362 |
| DIFF-ROT | 51,426 | -8,332 | -8,778 | 539 | 57,362 |
| DIFF-LAG7 | 52,803 | -8,269 | -7,836 | 658 | 57,362 |

- DIFF-SYNC, DIFF-ASYNC et DIFF-SAME sont exactement LAST pour les deux fenêtres BTC malgré 140 et 381 codes différents du SYNC sur 731 dates récentes. Codes propres/pairs différents sur 389/731 ; aucune décision nouvelle pour ces contrastes. DIFF-FIX4 modifie 118 décisions, 48 réparations classe 0 / 70 dommages classe 1, BA 55,775 %. Rotation et retard dégradent encore les scores. 
- Les contrôles de synchronisation forment 14/64 alias décisionnels LAST sur le panel. Aucun des 64 scores ne présente une borne positive contre LAST **ou** COUNT, ni BA ≥60 %. Maximum nominal XRP 2019, DIFF-SYNC/ASYNC/SAME tous exact LAST à 58,100 %. 
- Trois plafonds TRAIN soutenus ≥60 % : XRP 2019 OWN-OPP 60,460 % (329/365, réel 55,249 %), XRP 2019 DIFF-ROT 64,118 % (365/365, réel 54,729 %), LTC 2019 DIFF-SAME 61,164 % (288/365, réel 53,709 %). La rotation désynchronise la médiane de manière artificielle et le plafond optimise sur les labels du TEST ; il n'est pas une prédiction ni un candidat à retuner. Aucun plafond BTC n'atteint 60 %.

## Transport des BA (%)

| Actif | LAST | COUNT | RES-Q | OWN-OPP | PEER-SYNC | DIFF-SYNC | DIFF-ASYNC | DIFF-SAME | DIFF-FIX4 | DIFF-ROT | DIFF-LAG7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 51,651 | 51,005 | 52,750 | 49,793 | 51,005 | 51,005 | 51,005 | 50,237 | 46,535 | 50,006 |
| BTC 2020–21 | 57,362 | 57,365 | 57,362 | 54,745 | 53,103 | 57,362 | 57,362 | 57,362 | 55,775 | 51,426 | 52,803 |
| ETH 2019 | 56,510 | 52,652 | 53,818 | 53,054 | 52,384 | 52,824 | 54,353 | 50,933 | 53,069 | 55,804 | 52,698 |
| ETH 2020–21 | 55,271 | 57,356 | 52,546 | 52,836 | 51,708 | 51,598 | 51,515 | 51,308 | 52,400 | 52,399 | 51,874 |
| XRP 2019 | 58,100 | 56,267 | 50,558 | 55,249 | 56,538 | 58,100 | 58,100 | 58,100 | 56,086 | 54,729 | 52,602 |
| XRP 2020–21 | 56,684 | 55,998 | 49,312 | 52,754 | 56,307 | 56,684 | 56,684 | 56,684 | 54,240 | 52,177 | 50,818 |
| LTC 2019 | 53,709 | 54,557 | 53,498 | 52,718 | 51,141 | 53,138 | 53,138 | 53,709 | 52,913 | 49,962 | 49,565 |
| LTC 2020–21 | 53,245 | 51,372 | 52,735 | 49,698 | 52,155 | 48,667 | 50,336 | 53,245 | 52,233 | 54,151 | 50,542 |

Reproduction : `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP_2018_21 LTC_2018_21`. Aucun prix ou ordre publié, réserve 2022–26 fermée. TWIN et CUT restent descriptifs sans vecteurs appariés. Ne pas retuner.
