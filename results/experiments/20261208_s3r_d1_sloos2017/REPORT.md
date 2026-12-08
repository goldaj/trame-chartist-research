# D1-392 SLOOS2017 — quatre éditions de l'ancienne archive Fed
[Protocole](PROTOCOL.md) · [Code](../../../research/s3r_d1/sloos2017_d1_392.py) · [Agrégats](metrics.json)

| Enquête et tableau officiel | Date affichée, résumé et tableau | Grandes/moyennes : durcissement net | Petites : durcissement net |
|---|---|---:|---:|
| [Janvier](https://www.federalreserve.gov/boarddocs/snloansurvey/201702/table1.htm) | 6 fév. 2017 | +1,45 % | 0,00 % |
| [Avril](https://www.federalreserve.gov/data/sloos/201705/table1.htm) | 8 mai 2017 | −2,82 % | −2,90 % |
| [Juillet](https://www.federalreserve.gov/data/sloos/201708/table1.htm) | 31 juil. 2017 | −3,95 % | −4,11 % |
| [Octobre](https://www.federalreserve.gov/data/sloos/201710/table1.htm) | 6 nov. 2017 | −8,45 % | −8,82 % |

Les quatre paires de dates affichées concordent. L'édition de juillet se situe en juillet malgré le chemin `201708` ; le mois dans le nom du fichier n'est pas un repère de publication. Les dix catégories d'effectifs et les deux totaux ont été vérifiés à chaque édition, ainsi que l'arrondi des pourcentages. Dix-neuf éditions documentées avec les audits antérieurs; seulement quinze heures déclarées déjà qualifiées ailleurs. Il reste à qualifier l'heure de 2017 via les PDF. Aucun ajustement, jointure BTC ou lecture de la réserve.

Rejouer `python research/s3r_d1/sloos2017_d1_392.py --fetch` puis sans `--fetch`. Deux analyses des mêmes captures identiques ; SHA-256 `30ad2b55985b89707ad73ea7295942241e27ff3efdf055f8de22ee35cd434310`.
