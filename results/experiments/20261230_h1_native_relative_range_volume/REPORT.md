# H+1 · Étendue et volume relatifs : huit têtes, aucune nouvelle décision

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](METRICS.json). Préenregistrement `1767f615a24664414841e81b23b9fdd67b07f888` avant calcul. 16 fichiers SHA-256 vérifiés, 132/132 BA parent reproduites, 16 nouveaux scores, 148 scores/rejeux. Deux reprises exactes (8.719 et 7.767 s, SHA-256 agrégat complet `07d4d4abb96ad961a93c8d8c4915040f2f1d20e2a77b2887f2caf49624563f5f`), 19842 nouvelles fixtures et 364 préfixes.

| Fenêtre | LAST BA | Tous les huit nouveaux bras | Borne absolue des huit | Basculements par bras |
|---|---:|---:|---:|---:|
| 2019AugSep | 54,954% | 54,954% | 52,848% | 0/1335 |
| 2019NovDec | 57,019% | 57,019% | 54,691% | 0/1335 |

**Les 16/16 vecteurs de décision sont exactement identiques à LAST**, sur 2 670 heures par bras. Le résultat ne signifie pas que les codes soient identiques : le retard modifie 921/1 335 codes dans chacune des deux fenêtres pour RV-DIFF3 et RV-JOINT3. Les tables de différence, de couple et de rangs fins ne modifient pourtant pas un seul choix. Toutes les cellules vues en MONITOR étaient présentes en TRAIN (0 inédites dans les 16 lignes). Les rangs fins présentent 18 états observés sur 34 théoriques, compatibles avec des rangs principalement pairs ; on ne déduit pas davantage sur les états jamais activés. Aucun score n'est un indicateur de profit.

La différence de rangs avait modifié 136 décisions en J+1 (sans dépasser LAST) ; elle ne se transporte donc pas comme nouveau décideur à l'heure avec ce fit. Ne pas élargir ou retuner ici la seule granularité : il faut une information qui influence la frontière du modèle. 0/16 bornes positives LAST, 0/16 LAST et COUNT, 0/16 ≥60 %, aucune promotion. Réserve fermée.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py <2018H1> <2018Q3> <2018Q4> <2019natif>`. Aucun prix, poids ou résultat individuel publié.
