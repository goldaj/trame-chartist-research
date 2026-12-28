# Résidu de dérive relative H+1

Protocole gelé `43f23700e2e2701129bcb5815d82701edba40235`, correction de nom d'indice avant obtention du rapport `5943fd6ca40037c47efe197d1bd6c6f3654fa121`. 1 225 fixtures, 16 SHA, 8 734 TRAIN 2018 / 1 438 +1 438 DEV, 16 évaluations. Cohérence du parent LOC2 vérifiée sur les côtés opposés. Réserve fermée.

| Lot | Bras | BA | NLL | R/D vs LAST | Borne basse vs LAST | Borne basse vs LOC2 |
|---|---|---:|---:|---:|---:|---:|
| 2019AugSep | LAST | 55,015 % | 0.68857 | 0/0 | 0,000 pp | -0,654 pp |
| 2019AugSep | LOC2 | 54,745 % | 0.68714 | 38/45 | -1,221 pp | 0,000 pp |
| 2019AugSep | DRIFT | 55,015 % | 0.68869 | 0/0 | 0,000 pp | -0,654 pp |
| 2019AugSep | MID | 55,015 % | 0.68625 | 0/0 | 0,000 pp | -0,654 pp |
| 2019AugSep | FULL | 54,744 % | 0.68743 | 25/31 | -1,007 pp | -0,601 pp |
| 2019AugSep | SAMESIDE | 54,744 % | 0.68743 | 25/31 | -1,007 pp | -0,601 pp |
| 2019AugSep | LAG | 54,398 % | 0.68739 | 49/60 | -1,914 pp | -0,995 pp |
| 2019AugSep | SAMESIDE_LAG | 54,745 % | 0.68711 | 38/45 | -1,221 pp | 0,000 pp |
| 2019NovDec | LAST | 56,893 % | 0.68372 | 0/0 | 0,000 pp | -0,904 pp |
| 2019NovDec | LOC2 | 56,951 % | 0.68065 | 33/33 | -0,795 pp | 0,000 pp |
| 2019NovDec | DRIFT | 56,893 % | 0.68311 | 0/0 | 0,000 pp | -0,904 pp |
| 2019NovDec | MID | 56,893 % | 0.68030 | 0/0 | 0,000 pp | -0,904 pp |
| 2019NovDec | FULL | 57,349 % | 0.68001 | 25/19 | -0,280 pp | -0,095 pp |
| 2019NovDec | SAMESIDE | 57,349 % | 0.68001 | 25/19 | -0,280 pp | -0,095 pp |
| 2019NovDec | LAG | 56,801 % | 0.68166 | 38/40 | -1,017 pp | -0,568 pp |
| 2019NovDec | SAMESIDE_LAG | 56,951 % | 0.68089 | 33/33 | -0,795 pp | 0,000 pp |

651 puis 614 origines de côtés égaux. FULL et SAMESIDE sont des renumérotations exactes : aucune décision différente sur les deux fenêtres, NLL identiques. DRIFT et MID isolés répliquent LAST, SAMESIDE_LAG réplique LOC2 en décision. SAMESIDE récent 57,349 % vs LAST 56,893 % (25R19D, borne −0,280 pp) et LOC2 56,951 % (borne −0,095 pp). Août-septembre 54,744 % contre LAST 55,015 % (25R31D, borne −1,007 pp), aucune robustesse temporelle ni confirmation 60 %. Ne pas retuner la cohorte favorable. CUT gelé descriptif seulement ; vecteurs exacts non appariés. Premier essai arrêté sur construction de rapport (IndexError) avant métriques, correction de variable locale uniquement.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Aucun prix, prévisions individuelles ou poids publié.
