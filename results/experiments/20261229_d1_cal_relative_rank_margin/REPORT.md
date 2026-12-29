# J1 — Comparer les rangs de marge des experts plutôt que les marges brutes

**Négatif pour l'objectif.** Le rang individuel TRAIN est réellement différent de la marge brute, mais cette représentation ne suffit pas à choisir les bonnes erreurs. Sur 6 fenêtres ×8 donneurs, 6 704 désaccords paire-origine ; RANK modifie 2 489 états vs RAW et 2 913 vs RANK-LAG7, sans égalités observées. Cependant RANK ne change que 820 décisions par rapport à RAW, réparties sur sept des 48 couples fenêtre/donneur. Ce sont des comptes de paires, pas d'origines distinctes. Sur au moins 1 669 paires-origines, l'état a changé sans changement de décision (borne issue des deux marges, pas intersection mesurée).

[Protocole avant calcul](PROTOCOL.md), commit 345b7d19c5a7be1b26b34d243c2bca5068677c02. [Parent](../20261229_d1_cal_envelope_screen/REPORT.md). Même série et fenêtres, code, état TRAIN puis CAL, aucun accès 2022–26. 54/54 BA experts et 48/48 enveloppes parent exactes à 1e-12. 3 292 fixtures (16 tables, 3 276 rangs avec ex-aequo et transformation monotone), 116 contrôles préfixe. Deux replays finaux identiques 4,665 s /4,590 s, moteur JS synchrone Dot. Première exécution appariée vs LAST, DONOR, GLOBAL et seconde complétée par comparaisons RAW/LAG7 prévues, sans changement des règles ni ajustement.

## TEST 2020–21 · 731 jours, LAST 57,362 %

| Donneur | Désaccords | RANK ≠ RAW | RANK ≠ LAG7 | GLOBAL | RAW | RANK | RANK-LAG7 | INVERSE | Borne RANK vs LAST (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| COUNT8 | 232 | 125 | 106 | 57,362 | 57,362 | 55,734 | 55,073 | 54,620 | -3,939 |
| LAG7 | 376 | 155 | 0 | 48,279 | 48,279 | 53,885 | 53,885 | 51,757 | -5,831 |
| CLOSELOC | 37 | 0 | 31 | 57,132 | 57,132 | 57,132 | 57,108 | 57,362 | -1,507 |
| BODY | 0 | 0 | 0 | 57,362 | 57,362 | 57,362 | 57,362 | 57,362 | 0,000 |
| GAP | 201 | 201 | 44 | 57,362 | 57,362 | 57,362 | 54,747 | 55,035 | 0,000 |
| WICK | 1 | 0 | 1 | 57,362 | 57,362 | 57,362 | 57,362 | 57,362 | 0,000 |
| ACTIVITY | 331 | 150 | 169 | 57,362 | 57,362 | 55,281 | 54,785 | 53,410 | -4,455 |
| RANGE | 368 | 0 | 168 | 49,370 | 53,278 | 53,278 | 54,803 | 53,454 | -6,660 |

- LAG7 (donneur au plafond suffisant identifié dans le parent) : RANK 53,885 % vs RAW/GLOBAL 48,279 ; borne +2,792 pp vs RAW. Mais le témoin décalé à sept jours donne **exactement les mêmes décisions**, car son état de rang ne change sur aucun des 376 désaccords. Borne −5,831 pp vs LAST. 58 réparations, 97 dommages. Ce n'est pas une preuve d'information synchronisée.
- RANGE : RANK = RAW, 53,278 %, inférieur au témoin retardé 54,803 % et à LAST. COUNT8 : 125 états changent vs RAW, 107 décisions, RANK 55,734 % (borne −3,939 pp vs LAST). ACTIVITY : RANK 55,281 % (borne −4,455). GAP et BODY donnent le repli LAST ; BODY n'a aucun désaccord.
- Sur 2017, WICK RANK 53,168 % bat RAW/GLOBAL 47,637 (borne +0,846 pp), mais reste sous LAST 53,403 (borne −3,858) et la borne vs RANK-LAG7 est −0,545. Ce cas et LAG7 récent sont les deux seuls gains ponctuels à borne strictement positive vs RAW parmi les 48 comparaisons RANK. Aucun ne résiste simultanément à LAST, RAW et LAG7. Aucun bras sur les 240 n'atteint 60 % ; le meilleur 57,362 % reproduit LAST. Pas de multiplicité ajustée, donc ne pas qualifier d'inférence confirmatoire.
- La règle de rang conserve l'ordre interne de confiance mais ne rend pas les probabilités des experts calibrées ; leurs erreurs sont dépendantes et viennent de la même source OHLCV. Pas d'optimisation supplémentaire du seuil, des classes ou de la longueur de retard sur ces dates. Les tables CAL restent congelées ; tous les bras conservent le même dénominateur même quand le donneur est inactif.

**Comptage :** 54 scores experts +48 plafonds rejoués, 240 scores routeurs TEST (48 GLOBAL témoins, 192 conditionnels), total342 diagnostics et scores. Aucun prix brut, poids, marge par origine, prédiction individuelle ou réserve publié. TWIN gelé descriptif seulement ; aucun résultat de rendement financier ni promotion.
