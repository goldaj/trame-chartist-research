# D1-391 SLOOS2018 — quatre éditions, une date HTML hors de l'année
[Protocole](PROTOCOL.md) · [Code](../../../research/s3r_d1/sloos2018_d1_391.py) · [Agrégats](metrics.json)

| Enquête et tableau officiel | Date affichée, résumé et tableau | Grandes/moyennes : durcissement net | Petites : durcissement net |
|---|---|---:|---:|
| [Janvier](https://www.federalreserve.gov/data/sloos/sloos-201802-table1.htm) | 5 fév. 2018 | −10,00 % | 0,00 % |
| [Avril](https://www.federalreserve.gov/data/sloos/sloos-201804-table1.htm) | 6 juin **2019** | −11,27 % | −2,99 % |
| [Juillet](https://www.federalreserve.gov/data/sloos/sloos-201807-table-1.htm) | 6 août 2018 | −15,94 % | −7,58 % |
| [Octobre](https://www.federalreserve.gov/data/sloos/sloos-201810-table-1.htm) | 13 nov. 2018 | −15,94 % | −3,08 % |

Le [résumé d’avril 2018](https://www.federalreserve.gov/data/sloos/sloos-201804.htm) affiche lui aussi juin 2019. Même une concordance entre deux pages ne suffit donc pas à établir l'ordre de sortie. Prochain contrôle utile : comparer les 12 effectifs de cette édition au PDF Fed relié, et relever l'heure imprimée. Aucun ajustement ni jointure BTC. Quinze éditions contrôlées avec les audits antérieurs.

Les chemins de janvier et avril ont été résolus à partir des liens officiels après trois 404 sur les chemins déduits. Les anciennes pages incluent des duplications visuelles de l'en-tête « Total » ; le code exige une seule ligne canonique non dupliquée pour chaque cellule, valide les effectifs et les pourcentages. Rejouer `python research/s3r_d1/sloos2018_d1_391.py --fetch` puis sans `--fetch`. Deux lectures identiques ; SHA-256 `401928c4ad0cc5763cd77f529ab6cd40b96e3a0ab7246fa863bb993a5197d136`. Réserve 2022–26 fermée.
