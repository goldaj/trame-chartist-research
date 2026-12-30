# GRAM J+1 · Syntaxe des périodicités courtes

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Préenregistrement `b7e9fad03749d9db79da884d2b3ede0ed38d2a58`. 450/450 BA parent reproduites, 54 nouvelles, 504 évaluations/rejeux. 256 mots synthétiques, 56 ordres modifiés par rotation, 116 préfixes, invariances de complément et de renversement du taux de désaccord vérifiées ; deux exécutions identiques (22,371 et 21,822 s). 60 106 fixtures historiques, 11 340 enveloppes, 19 737 étendue-volume, plus 256 périodicités. Aucune valeur brute ni prévision par cas publiée.

| MONITOR | LAST | COUNT8 | TRANS | P2 | P3 | CMP | JOINT | CMP rot | CMP lag7 | PHASE | PHASE rot | PHASE lag7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 55,274 | 51,340 | 44,606 | 49,282 | 44,075 | 49,193 | 49,276 | 44,042 | 45,354 | 43,458 | 52,318 |
| 2016 | 46,932 | 54,954 | 49,194 | 50,073 | 48,114 | 47,811 | 49,551 | 50,247 | 49,771 | 48,123 | 47,234 | 47,564 |
| 2017 | 53,403 | 49,180 | 53,313 | 45,740 | 51,130 | 52,254 | 49,609 | 47,965 | 50,926 | 47,011 | 47,461 | 50,238 |
| 2018 | 55,632 | 51,347 | 55,659 | 53,808 | 50,171 | 55,632 | 48,621 | 51,626 | 53,227 | 48,127 | 51,865 | 50,345 |
| 2019 | 48,995 | 50,239 | 52,799 | 53,247 | 51,904 | 49,277 | 54,116 | 52,568 | 47,017 | 53,615 | 50,011 | 53,064 |
| 2020–21 | 57,362 | 52,992 | 48,853 | 49,095 | 50,427 | 53,906 | 52,898 | 52,909 | 52,005 | 55,462 | 52,906 | 50,658 |

- **2019 PHASE** : 53,615 % contre LAST 48,995 %, 86 réparations/69 dommages, borne +0,175 pp LAST, mais −2,118 COUNT8, −3,699 TRANS, −1,297 rotation et −4,546 retard. Pas un gain établi.
- **2020–21 PHASE** : 55,462 % vs LAST 57,362 %, 73R/85D (classe0 27R43D, classe1 46R42D), borne −4,547 LAST, +0,061 COUNT, +2,550 TRANS, −1,486 rotation, +1,186 retard. Codes différents de la rotation sur 514/731 jours et du retard sur 561/731 ; aucune cellule MONITOR inconnue pour ce bras. L'information d'ordre semble distincte, mais ne transporte pas la performance. CMP 53,906 % (64R classe0,104D classe1, borne −5,890 LAST).
- CMP 2018 exactement LAST (0 changement), 2016 identique à MED-MAG et MEAN-LAG7, 2019 une seule correction. Le renversement de mot conserve m2 et m3, donc ne constituerait pas un témoin indépendant de ces marges. La continuation de phase est un code historique, non un calcul des futurs signes.

5/54 bornes positives LAST, 0/54 LAST+COUNT, 0/54 BA ≥60 %, 0/54 bornes absolues ≥60 %. Aucun seuil ajusté ; aucune promotion. Réserve 2022–26 fermée. Reproduction : node run.js avec le CSV strictement épinglé (lignes 1–3654).
