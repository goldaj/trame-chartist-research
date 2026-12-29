# Réception irrégulière des pairs : stress test causal

29 décembre 2026. [Protocole](PROTOCOL.md) gelé au commit 7ed103da069936d222de4c1fb14c19ae03054ff8. Les barres historiques sont réelles, les retards sont **artificiels**. Deux replays identiques octet pour octet, SHA-256 `370e2d90dd99b3c6b36686ee294f6c1a781b95aaff78c61f44b7383fc4873958`, 16 archives vérifiées, 564 contrôles de préfixe, 160 TRAIN par actif. 168 évaluations (72 témoins répétés, 96 bras sous délai), 24 fenêtres de comparaison ; chaque ligne 365 ou 731 jours. Aucune réserve 2022–2026.

## Résultats appariés

BA en %. Nombre d'origines avec au moins un pair non frais et au moins un pair âgé de 2 jours. Toutes les différences, bornes appariées, réparations, dommages et flips sont dans [metrics.json](metrics.json).

| Calendrier | Cible | DEV | Non frais | Âge≥2 | LAST | COUNT8 | FULL | ZERO | CARRY | UNKNOWN | AGE |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| rotated-fixed | BTC | 2019–2019 | 365/365 | 0 | 51,005 | 47,367 | 51,005 | 51,005 | 51,751 | 51,005 | 51,005 |
| rotated-fixed | BTC | 2020–2021 | 731/731 | 0 | 57,362 | 55,636 | 57,362 | 57,362 | 51,611 | 57,362 | 57,362 |
| rotated-fixed | ETH | 2019–2019 | 365/365 | 0 | 56,510 | 51,904 | 52,652 | 54,433 | 52,065 | 54,433 | 54,433 |
| rotated-fixed | ETH | 2020–2021 | 731/731 | 0 | 55,271 | 51,169 | 57,356 | 55,161 | 54,216 | 55,161 | 55,161 |
| rotated-fixed | XRP | 2019–2019 | 365/365 | 0 | 58,100 | 53,899 | 56,267 | 56,787 | 52,104 | 56,787 | 56,787 |
| rotated-fixed | XRP | 2020–2021 | 731/731 | 0 | 56,684 | 51,982 | 55,998 | 57,087 | 56,320 | 57,087 | 57,087 |
| rotated-fixed | LTC | 2019–2019 | 365/365 | 0 | 53,709 | 54,032 | 53,311 | 54,032 | 52,185 | 54,032 | 54,032 |
| rotated-fixed | LTC | 2020–2021 | 731/731 | 0 | 53,245 | 55,104 | 54,096 | 52,430 | 53,639 | 52,430 | 52,430 |
| weekly-outage | BTC | 2019–2019 | 209/365 | 157 | 51,005 | 47,367 | 51,005 | 52,221 | 51,253 | 50,841 | 52,751 |
| weekly-outage | BTC | 2020–2021 | 416/731 | 312 | 57,362 | 55,636 | 57,362 | 52,829 | 56,945 | 54,555 | 51,907 |
| weekly-outage | ETH | 2019–2019 | 261/365 | 156 | 56,510 | 51,904 | 52,652 | 51,700 | 52,525 | 53,197 | 52,098 |
| weekly-outage | ETH | 2020–2021 | 521/731 | 313 | 55,271 | 51,169 | 57,356 | 57,703 | 53,554 | 54,597 | 51,130 |
| weekly-outage | XRP | 2019–2019 | 261/365 | 157 | 58,100 | 53,899 | 56,267 | 51,961 | 55,988 | 53,024 | 53,024 |
| weekly-outage | XRP | 2020–2021 | 521/731 | 313 | 56,684 | 51,982 | 55,998 | 56,758 | 57,840 | 56,293 | 56,293 |
| weekly-outage | LTC | 2019–2019 | 209/365 | 157 | 53,709 | 54,032 | 53,311 | 53,836 | 52,763 | 52,342 | 51,937 |
| weekly-outage | LTC | 2020–2021 | 417/731 | 313 | 53,245 | 55,104 | 54,096 | 52,537 | 50,167 | 51,620 | 50,570 |
| staggered-delay | BTC | 2019–2019 | 365/365 | 0 | 51,005 | 47,367 | 51,005 | 51,005 | 50,923 | 51,005 | 51,005 |
| staggered-delay | BTC | 2020–2021 | 731/731 | 0 | 57,362 | 55,636 | 57,362 | 57,362 | 55,391 | 57,362 | 57,362 |
| staggered-delay | ETH | 2019–2019 | 365/365 | 0 | 56,510 | 51,904 | 52,652 | 55,688 | 54,003 | 57,462 | 57,462 |
| staggered-delay | ETH | 2020–2021 | 731/731 | 0 | 55,271 | 51,169 | 57,356 | 55,463 | 51,898 | 53,501 | 53,501 |
| staggered-delay | XRP | 2019–2019 | 365/365 | 0 | 58,100 | 53,899 | 56,267 | 57,360 | 60,649 | 58,673 | 58,673 |
| staggered-delay | XRP | 2020–2021 | 731/731 | 0 | 56,684 | 51,982 | 55,998 | 57,242 | 55,912 | 52,807 | 52,807 |
| staggered-delay | LTC | 2019–2019 | 365/365 | 0 | 53,709 | 54,032 | 53,311 | 53,709 | 54,512 | 53,709 | 53,709 |
| staggered-delay | LTC | 2020–2021 | 731/731 | 0 | 53,245 | 55,104 | 54,096 | 52,690 | 53,549 | 52,690 | 52,690 |

## Constat

- BTC, retard fixe : ZERO, UNKNOWN et AGE reproduisent exactement LAST sur les deux fenêtres ; CARRY tombe à 51,611 % contre 57,362 % en 2020–21 (borne vs LAST −10,175 pp). Retard hebdomadaire : CARRY 56,945 % (borne vs ZERO +1,231 pp mais vs LAST −2,365 pp), UNKNOWN 54,555 %, AGE 51,907 %. Retard décalé : CARRY 55,391 %, LAST 57,362 %. Le calendrier périodique de délai 0–2 peut faire arriver plusieurs événements ensemble : la dernière date effectivement reçue peut rester âgée de moins de 2 jours, constaté dans les deux fenêtres.
- UNKNOWN reproduit exactement ZERO sur 12/24 fenêtres ; AGE et UNKNOWN reproduisent tous deux ZERO sur 12/24. Retard fixe : nombre de pairs non frais constant, donc le tag d'absence n'ajoute pas d'information variable. L'identité des tags ne justifie pas de confondre absence et baisse ; ailleurs les décisions divergent. Plus de dimensions peut raréfier les cellules sur seulement 160 dates TRAIN.
- **XRP 2019, calendrier décalé, CARRY : 60,649 %** vs LAST 58,100 %, COUNT8 53,899 %, ZERO 57,360 %, FULL 56,267 %. Bornes respectives +0,182/+3,820/+0,907/+0,622 pp ; 26 réparations et 14 dommages vs LAST. Mais 2020–21 : CARRY 55,912 % vs LAST 56,684 %, borne −2,737 pp. Ce point à 60 % n'est ni BTC, ni confirmé sur une fenêtre indépendante, ni un gain associé à une vraie horloge de réception. Il s'agit d'une perturbation artificielle et d'une comparaison multiple non corrigée. 1 bras-fenêtre(s) avec borne positive vs LAST, COUNT et ZERO ; aucune règle promue.
- Le résultat défend une séparation de la **sémantique** des champs (date de mesure, date de réception, âge, absent) indépendamment du gain directionnel. Il n'autorise ni à considérer un retard donné comme signal, ni à interpréter artificiellement une donnée non disponible. Une véritable évaluation macro nécessite la première date de réception réelle. Ne pas retuner les calendriers ; les références TWIN/CUT ne sont pas appariées, but 60 % BTC inchangé.

## Reproduction

Python/NumPy, un seul thread, deux exécutions de `timeout 60 python run.py <six dossiers natifs>` dans l'ordre BTC 2018–19 / BTC 2020–21 / ETH 2018–19 / ETH 2020–21 / XRP / LTC. Compter les dates disponibles, ne pas republier les barres ni des sorties par date. Le fichier métrique est la sérialisation des agrégats, pas la copie de données brutes.
