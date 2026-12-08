# H1-488 SLOOSCLOCKJAN20 — le PDF confirme la borne de février
[Protocole](PROTOCOL.md) · [Code](../../../research/s3r_exotic/sloosclockjan20_h1_488.py) · [Agrégats](metrics.json)

Le [PDF de janvier 2020](https://www.federalreserve.gov/data/documents/sloos-202001-fullreport.pdf) déclare le **3 février à 14 h ET**, soit 19 h UTC ; pour une jointure horaire, prendre la borne conservatrice de 20 h UTC. Le [résumé](https://www.federalreserve.gov/data/sloos/sloos-202001.htm) affiche lui aussi le 3 février ; le [tableau HTML](https://www.federalreserve.gov/data/sloos/sloos-202001-table-1.htm) affiche le 30 janvier. Les douze cellules d'effectifs (cinq réponses et un total pour chaque classe) sont pourtant exactement les mêmes dans les deux documents. Ne pas traiter la date HTML antérieure comme preuve que les chiffres étaient déjà disponibles.

Cela porte à **20** le nombre d'enquêtes régulières 2017–2021 documentées avec heure déclarée. Le supplément de septembre reste distinct. Il ne s'agit pas d'une mesure de première livraison réseau. Aucun fit ni changement des anciens pilotes, réserve fermée.

Rejouer `python research/s3r_exotic/sloosclockjan20_h1_488.py --fetch` puis sans `--fetch` après D1-403. Empreinte du tableau vérifiée, deux analyses exactes ; SHA-256 `bdd19552c207ba0b327dce07790383ef90ea48c2e43cf3d9893739aa414ff1c3`.
