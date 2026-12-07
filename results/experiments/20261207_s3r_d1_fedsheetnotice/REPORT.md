# D1-359 · FEDSHEETNOTICE : le 19 mars 2020 peut être réintégré

Le document Fed du [19 mars 2020](https://www.federalreserve.gov/releases/h41/20200319/h41.htm) porte bien sa date de publication et une heure annoncée (16 h 30 EDT), mais dans une entête différente. Une fois la date validée dans le document original, l’adaptateur normalise uniquement cette entête ; les tables 1 et 5 n’ont pas changé de règles d’extraction. Le mercredi du 18 mars est concordant entre les tables. Les contrôles 12→19 et 19→26 reproduisent exactement les trois deltas de moyenne.

Le document annonce des regroupements de lignes dans la table 5. Le total des actifs est présent mais ce test ne prouve pas l’équivalence de chaque sous-poste et n’accélère pas la date utilisable (21 mars UTC, garde J+2). L’heure annoncée n’est pas une preuve d’accès horodaté. Avec [D1-357](../20261207_s3r_d1_fedsheetshock/REPORT.md), les neuf éditions de mars-avril sont désormais qualifiées en comptant les deux formats, sans modification de l’audit d’origine. Aucun modèle.

[Protocole](PROTOCOL.md), [code](../../../research/s3r_d1/fedsheetnotice_d1_359.py), [agrégats et empreintes](metrics.json). Deux répliques identiques ; fausse date et troncature rejetées. Commande : `PYTHONPATH=$PWD python research/s3r_d1/fedsheetnotice_d1_359.py daily357/private daily357/metrics.json`. Aucun montant brut republié, réserve fermée.
