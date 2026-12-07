# H1-295 COUNTERVOICE : la dépendance prix–flux ne bat pas CUT

[Protocole](../../../research/s3r_exotic/PROTOCOL_295_COUNTERVOICE.md) gelé à `7a9bcf705b06b7bc52dd3dd48df28ba417cdbd1a`. Deux fréquences pour chacune des fenêtres 6 h et 24 h, remplacées par information mutuelle et log du rapport des chances, avec +0,5 par cellule. Cohorte de 43 800 origines Bitstamp 2017–21 ; 37 404 avec 25 heures Binance contiguës, 34 204 ajustées après entraînement minimal. L’heure de décision n’entre pas dans la fenêtre.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| COUNTERVOICE | 55,640 % | 0,245723 |
| Marginales | 55,641 % | 0,245647 |
| Prix décalé d'une heure | 55,685 % | 0,245638 |

551 décisions changées. Différence appariée vs CUT [−0,178 ; +0,029] point (IC95 % par mois), une année sur cinq gagnée. L'interaction ne s'isole pas des témoins, pas de gain qualifié.

`python -m research.s3r_exotic.countervoice_h1_295 --private crossvenue02 --out exotic295`, cache déjà qualifié et épinglé (empreintes agrégées dans metrics). Fixtures table indépendante, concordante et discordante, causalité et absence de données futures ; deux replays CPU identiques. Aucun téléchargement, aucune réserve ni sortie individuelle publiée.
