# Routeur H+1 sur les erreurs passées du décodeur

[Protocole](PROTOCOL.md) figé avant calcul : `61ce8791299df66e6305a580cd1ac0eb895db558`. 16 archives SHA-256 conformes, 1 024 fixtures exhaustives, deux exécutions identiques octet pour octet. 4335 cibles pour le décodeur, 4416 pour le routeur, 1 425 par fenêtre DEV. Les deux étages d'apprentissage sont disjoints ; les erreurs viennent du décodeur fixé, jamais du routeur lui-même. Une seule nouvelle décision par clôture ; la correction est appliquée avant de révéler le prochain résultat. Aucun oracle n'est évalué, car aucune sélection a posteriori n'est nécessaire ici.

| Bras | Août–sept. 2019 BA % | Nov.–déc. 2019 BA % | Δ borne vs COUNT8 (pp), fenêtres 1/2 | Réparations / dommages vs COUNT8, 1/2 |
|---|---:|---:|---:|---:|
| LAST | 54.965 | 56.995 | -1.149 / -0.387 | 21/25 ; 12/11 |
| COUNT8 | 55.370 | 56.944 | 0.000 / 0.000 | 0/0 ; 0/0 |
| STATIC | 55.370 | 56.944 | 0.000 / 0.000 | 0/0 ; 0/0 |
| ERR1 | 55.370 | 56.944 | 0.000 / 0.000 | 0/0 ; 0/0 |
| ERR8 | 55.123 | 56.789 | -0.587 / -0.530 | 5/8 ; 6/8 |
| STREAK | 55.370 | 56.944 | 0.000 / 0.000 | 0/0 ; 0/0 |
| DELAY | 54.768 | 57.141 | -1.119 / -0.151 | 3/11 ; 8/5 |

STATIC, ERR1 et STREAK reproduisent exactement COUNT8 sur les 2 850 occasions. ERR8 modifie 13 puis 14 décisions, avec pertes nettes dans les deux fenêtres. Le témoin DELAY, 3 réparations/11 dommages puis 8/5, échoue à transporter son signe d'effet ; certes 57,141 % ponctuel en seconde fenêtre, mais borne vs COUNT8 −0,151 pp et vs LAST −0,254 pp. COUNT8 commet 639 puis 614 erreurs, mais l'ampleur des erreurs disponibles ne démontre pas un routeur capable de les corriger. Une estimation calibrée sur la première moitié de 2018 puis une mémoire des erreurs sur la seconde ne suffit pas à franchir le plafond. Comparaison non appariée aux références CUT/TWIN ; aucune promotion. Réserve 2022–2026 fermée.

[Code](runner.py) · [Métriques agrégées](METRICS.json).
