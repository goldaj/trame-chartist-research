# J+1 · Les contacts avec les niveaux médians antérieurs ne dépassent pas les clôtures

[Protocole](PROTOCOL.md) et [code](check.js) gelés avant calcul, commit `76a17e608d473bf3c3f0e39599dda427eda830df`. Entrée historique pré-2022 strictement bornée. 48 évaluations/rejeux (12/12 scores LAST et COUNT8 reproduits, 36 nouvelles fenêtres/bras dont 18 témoins) ; pas 48 nouveaux modèles. 945 géométries, 6 561 fixtures (2 176 / 826 / 2 261 codes différents entre niveaux médians et clôtures), 116 contrôles préfixes, deux exécutions identiques en 2,440 s et 2,441 s, empreinte FNV64 des agrégats `98f35e795169a821`.

| Cible (année de test) | LAST | COUNT8 | MID-BODY | CLOSE-BODY | MID-RANGE | CLOSE-RANGE | MID-WICK | CLOSE-WICK |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 (365) | 44,059 | 55,274 | 48,582 | 45,658 | 51,687 | 44,059 | 44,592 | 45,557 |
| 2016 (366) | 46,932 | 54,954 | 48,480 | 47,271 | 48,727 | 49,057 | 52,353 | 46,520 |
| 2017 (365) | 53,403 | 49,180 | 50,487 | 50,559 | 54,356 | 51,052 | 49,198 | 52,804 |
| 2018 (365) | 55,632 | 51,347 | 51,604 | 52,379 | 43,862 | 46,292 | 48,711 | 54,277 |
| 2019 (365) | 48,995 | 50,239 | 51,091 | 52,068 | 52,251 | 55,525 | 49,644 | 52,636 |
| 2020–2021 (731) | 57,362 | 52,992 | 55,354 | 55,688 | 51,329 | 55,426 | 54,386 | 53,945 |

Sur 2020–21, les niveaux médians au sein du corps font **55,354 %** contre **55,688 %** pour les clôtures antérieures et LAST 57,362 %. Ils changent 288 codes, 103 décisions versus le témoin (53R50D), mais 88R87D vs LAST : tous les gains concernent les hausses, tous les dégâts les non-hausses. La BA baisse de 2,008 pp malgré le compte brut presque équilibré (borne appariée −4,731 pp). La simple étendue donne un recul de 4,097 pp contre les clôtures (borne −7,552). Les mèches donnent +0,441 pp contre les clôtures, 153R153D (83/65 non-hausses, 70/88 hausses), borne −3,953. Leur oracle à double support atteint 58,943 % sur 715/731 origines, toujours en dessous de 60 % : ce n'est pas une règle causale.

Seules deux des 18 comparaisons réelles ont une borne positive contre leur témoin de niveaux (RANGE2015 et WICK2016), aucune simultanément contre LAST et COUNT8. Sur tous les 36 bras/fenêtres, 4 bornes positives LAST, une COUNT8, zéro conjoint, un alias LAST. Aucune BA ni plafond double ≥60 %. Les différences de code ne sont pas un gain et les contacts géométriques ne renseignent pas l'ordre intrabougie. Les témoins LAST/COUNT8 sont locaux ; aucun score ne reproduit CUT/TWIN par origine. Aucune promotion, aucun nouvel ajustement de seuil et réserve 2022–26 fermée.

[Résultats agrégés](metrics.json), sans sortie unitaire.
