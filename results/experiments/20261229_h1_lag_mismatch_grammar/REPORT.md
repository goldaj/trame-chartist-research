# Désaccords multi-lags H1 — transfert et témoins triplets

[Protocole](PROTOCOL.md) gelé dans `3b0e1d76266b85a6b2b2e7e7aff245ba3caa651e` avant tout fit. 16/16 SHA, 65 536 mots exhaustifs, 364 contrôles de préfixe, 4 215 cibles TRAIN et 2 × 1 335 TEST. Deux replays 16,524 s et 16,874 s, sorties identiques SHA-256 `6c8c98b6bc3c02d4a250eba76234324e6771ba8d376a5c71caf389b6bbae040a`. 30 scores, quatre témoins LAST/COUNT8 reproduits au millième de point du parent, 26 évaluations nouvelles. Les témoins égaux ne sont pas des signaux différents. Agrégats uniquement. Réserve fermée.

Les 614 triplets possibles donnent 1 228 codes réalisables sur 6 720 nominaux avec dernier signe. LAG12 a 228 codes possibles sur 480 ; la rotation et l'inversion du préfixe de quinze signes ont exactement les mêmes cardinalités réalisables pour chaque dimension. L'inversion intégrale conserve D(k), les bornes D(2)≤2D(1), D(3)≤3D(1) et la parité D(2) sont vérifiées exhaustivement ; aucune inférence de direction à partir de ces seules identités. LAG123 a 739 codes observés sur TRAIN ; respectivement 90/58 origines TEST hors support TRAIN, contre 10/7 pour LAG12. Les triplets tournés/inversés se distinguent du véritable triplet à 1258/1263 et 1172/1190 origines, mais ce sont des distinctions de code et non de décision. BAG et LOCAL23 ont exactement les mêmes décisions que LAST dans ces deux fenêtres, malgré leurs codes différents. 

## 2019AugSep (1335 heures)

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs COUNT8 | vs LAG1 | vs ROT apparié | vs REVERSE apparié |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 54.954 | 0/0 | 0.000 | -0.632 | -0.709 | -0.480 | 0.836 |
| COUNT8 | 55.268 | 4/0 | 0.078 | 0.000 | -0.428 | -0.176 | 1.179 |
| LAG1 | 55.139 | 8/6 | -0.274 | -0.680 | 0.000 | -0.290 | 1.013 |
| LAG2 | 53.108 | 56/82 | -3.258 | -3.597 | -3.626 | -2.513 | -1.471 |
| LAG3 | 53.954 | 8/20 | -1.665 | -2.008 | -2.081 | -1.461 | -0.313 |
| LAG12 | 52.013 | 112/154 | -4.870 | -5.153 | -5.053 | -3.684 | -2.090 |
| LAG123 | 53.707 | 253/274 | -4.485 | -4.776 | -4.643 | -1.645 | -1.475 |
| LAG12-ROT | 53.693 | 116/137 | -2.895 | -3.235 | -3.205 | 0.000 | -0.847 |
| LAG12-REVERSE | 52.248 | 123/164 | -4.543 | -4.835 | -4.746 | -3.704 | 0.000 |
| LAG12-BAG | 54.954 | 0/0 | 0.000 | -0.632 | -0.709 | -0.480 | 0.836 |
| LOCAL23 | 54.954 | 0/0 | 0.000 | -0.632 | -0.709 | -0.480 | 0.836 |
| LAG12-OLDER | 52.479 | 119/154 | -4.313 | -4.607 | -4.603 | -3.406 | -1.790 |
| LAG123-ROT | 52.263 | 213/253 | -5.672 | -5.905 | -5.868 | 0.000 | -2.596 |
| LAG123-REVERSE | 51.733 | 199/247 | -6.077 | -6.317 | -6.211 | -3.595 | 0.000 |
| LAG123-BAG | 54.954 | 0/0 | 0.000 | -0.632 | -0.709 | -0.177 | 0.491 |

## 2019NovDec (1335 heures)

| Bras | BA % | R/D vs LAST | Borne vs LAST pp | vs COUNT8 | vs LAG1 | vs ROT apparié | vs REVERSE apparié |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.019 | 0/0 | 0.000 | -0.157 | -0.172 | 0.801 | -0.376 |
| COUNT8 | 57.022 | 1/1 | -0.149 | 0.000 | -0.238 | 0.826 | -0.376 |
| LAG1 | 57.025 | 2/2 | -0.207 | -0.233 | 0.000 | 0.795 | -0.305 |
| LAG2 | 56.217 | 45/56 | -1.861 | -1.874 | -1.880 | -0.263 | -1.360 |
| LAG3 | 56.539 | 12/18 | -1.034 | -1.049 | -1.069 | 0.225 | -0.760 |
| LAG12 | 56.429 | 129/138 | -2.719 | -2.699 | -2.727 | -0.156 | -1.230 |
| LAG123 | 52.033 | 208/276 | -7.445 | -7.393 | -7.399 | -2.638 | -4.406 |
| LAG12-ROT | 54.433 | 101/137 | -4.414 | -4.387 | -4.390 | 0.000 | -3.130 |
| LAG12-REVERSE | 55.262 | 107/131 | -3.777 | -3.803 | -3.776 | -1.289 | 0.000 |
| LAG12-BAG | 57.019 | 0/0 | 0.000 | -0.157 | -0.172 | 0.801 | -0.376 |
| LOCAL23 | 57.019 | 0/0 | 0.000 | -0.157 | -0.172 | 0.801 | -0.376 |
| LAG12-OLDER | 54.264 | 92/129 | -4.482 | -4.461 | -4.461 | -2.156 | -3.258 |
| LAG123-ROT | 52.464 | 201/263 | -6.764 | -6.773 | -6.722 | 0.000 | -3.539 |
| LAG123-REVERSE | 53.513 | 188/236 | -6.028 | -6.011 | -6.029 | -1.251 | 0.000 |
| LAG123-BAG | 57.019 | 0/0 | 0.000 | -0.157 | -0.172 | 2.325 | 0.676 |

## Verdict

LAG1 est proche de LAST : 55,139/57,025 % contre 54,954/57,019 %, 8R6D puis 2R2D, bornes −0,274/−0,207 pp. COUNT8 a 4R0D et borne +0,078 pp en août–septembre, mais 1R1D et borne −0,149 en novembre–décembre (témoin déjà connu). LAG12 récent 56,429 % (129R138D, borne −2,719 pp), même par rapport à la rotation de dimension identique borne −0,156 pp. LAG123 53,707/52,033 % (253R274D puis 208R276D), plus de bascules mais une dégradation forte, et bornes négatives contre la rotation et l'inversion. L'augmentation du vocabulaire et le nombre de différences de code ne révèlent pas ici d'ordre prédictif robuste. Les 15 bras restent historiques exploratoires ; aucun transport ni promotion, ni seuil de 60 %. Ne pas retuner les lags sur ces dates. CUT non apparié, pas de conclusion de rendement. Prochaine recherche : information causale distincte ou mécanisme de sélection qui augmente le nombre de réparations sans accroître les dommages ; pas un lissage supplémentaire des mêmes mots.

Rejouer : `python run.py trame-btc-h1-2018/hourly trame-btc-h1-2018q3/hourly trame-btc-h1-2018q4/hourly trame-h1-native-four.jhYL0J`.
