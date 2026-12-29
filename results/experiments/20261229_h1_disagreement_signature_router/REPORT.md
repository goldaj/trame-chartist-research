# H+1 · La signature détaillée des désaccords ne transporte pas

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](METRICS.json). 4 215 TRAIN, 2 208 CAL-A, 2 208 CAL-B ; deux fenêtres de 1 335 origines BTC/USD Bitstamp 2019. 16 SHA, 364 contrôles de préfixe, 188 fixtures et contrôles synthétiques/chronologiques. Deux replays identiques (SHA-256 agrégat local `3fbb77fd9bba335a8a09f1f1abc454ee05f4a2d358167916d0fa1561f670a351`). Les métriques uniquement sont publiées, pas les observations, les cellules retenues ni leurs paramètres.

| Bras | Août–septembre BA | Rép./dég. | Borne vs LAST | Novembre–décembre BA | Rép./dég. | Borne vs LAST |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 54,954 % | 0/0 | 0,000 pp | 57,019 % | 0/0 | 0,000 pp |
| EXACT-RAW | 54,185 % | 75/91 | -2,336 pp | 58,365 % | 81/65 | 0,032 pp |
| EXACT | 53,129 % | 37/64 | -3,282 pp | 57,844 % | 50/40 | -0,392 pp |
| COARSE-RAW | 56,010 % | 38/27 | 0,085 pp | 57,541 % | 31/25 | -0,318 pp |
| COARSE | 54,954 % | 0/0 | 0,000 pp | 57,019 % | 0/0 | 0,000 pp |
| GLOBAL | 54,954 % | 0/0 | 0,000 pp | 57,019 % | 0/0 | 0,000 pp |
| LAG | 54,797 % | 43/45 | -1,274 pp | 55,252 % | 25/49 | -2,839 pp |
| ROT | 54,954 % | 0/0 | 0,000 pp | 57,019 % | 0/0 | 0,000 pp |

**Test primaire négatif.** 31 signatures exactes et 10 grossières opposables en CAL-A ; 5 signatures exactes passent le premier filtre, 4 restent après CAL-B, contre une grossière puis zéro. Les 897/859 signatures modifiées par rotation dans CAL-A/B conservent LAST et le nombre de votes ; aucun groupe ne passe les deux filtres dans ce témoin. GLOBAL et COARSE qualifié se replient aussi partout sur LAST. Les 101/90 bascules exactes sélectionnées se traduisent par 37R64D / 50R40D. Le bras exact qualifié échoue au critère de transport ; sa meilleure fenêtre reste sous60 %, avec borne négative. EXACT-RAW et COARSE-RAW montrent chacun un résultat descriptif local favorable sans qualification fiable. Ne pas sélectionner après coup la variante qui gagne.

**Plafonds de sélection.** Opposition disponible sur 1 106/1 335 et 1 107/1 335 fenêtres, oracle libre 92,454 / 92,100 % ; sur les seules cellules qualifiées, oracle 57,813 / 60,810 %. Même une sélection parfaite dans le premier masque ne peut pas atteindre60 %. La rotation qualifiée inactive ne contrôle pas un même nombre de bascules ; elle constitue un témoin de contenu en calibration, pas une comparaison à budget d'action égal en TEST. Un vote binaire opposable n'est pas une nouvelle source d'information. Aucun accès réserve, aucun signal promu.

Rejeu sur les quatre dossiers horaires déjà admis : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py DOSSIER_2018_S1 DOSSIER_2018_T3 DOSSIER_2018_T4 DOSSIER_2019`. 

**Erratum de référence** : le contrôle de regret cité au protocole est [le lot H1 local expert regret](../20261229_h1_local_expert_regret/REPORT.md). Aucun changement au protocole préenregistré ni au calcul.
