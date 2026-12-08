# H1-469 · FIXEDPAIRCLOCK : aucune simultanéité dans les deux paires à taux fixe

Les quatre XML couvrent les deux seules dates communes à deux et sept ans à taux fixe de [l’inventaire 2017–21](../20261208_s3r_d1_auctionfixed/REPORT.md). Les quatre types de taux, dates, identifiants et ratios sont cohérents avec l’API utilisée pour les sélectionner.

| Date | Diffusion brute à deux ans | Diffusion brute à sept ans | Écart |
|---|---:|---:|---:|
| 27 nov. 2017 | [11:32](https://www.treasurydirect.gov/xml/R_20171127_2.xml) | [13:04](https://www.treasurydirect.gov/xml/R_20171127_4.xml) | 92 min |
| 28 mai 2019 | [11:32](https://www.treasurydirect.gov/xml/R_20190528_2.xml) | [13:03](https://www.treasurydirect.gov/xml/R_20190528_4.xml) | 91 min |

Les clôtures compétitives sont respectivement 11:30 et 13:00 dans les deux paires. C’est une réfutation de la simultanéité pour les deux dates du panel, pas un constat universel. Le fuseau de `ReleaseTime` n’est toujours pas explicitement indiqué. Il faut donc étudier les maturités séparément à H+1 ; ne pas leur donner une heure de résultat commune ni les joindre sans horloge qualifiée.

[Protocole](PROTOCOL.md), [code](../../../research/s3r_exotic/fixedpairclock_h1_469.py), [empreintes et agrégats](metrics.json). Deux répliques identiques ; `python research/s3r_exotic/fixedpairclock_h1_469.py` nécessite D1-383 et les quatre XML en cache ; `--fetch` relance les quatre GET bornés. Aucun modèle, données individuelles BTC ou réserve ouverte.
