# H1 · L’aire BTC–ETH ne relève pas CUT ; les clôtures Binance atypiques sont exclues

Les 48 zips spot Binance BTC/USDT et ETH/USDT sont validés contre leur .CHECKSUM et le manifeste. **Sept heures par paire** donnent un temps de clôture non conforme à la bougie entière d’une heure, dans les mêmes sept mois (févr./mars/déc. 2020 et févr./avr./août/déc. 2021). Certaines se terminent avant l’heure nominale ; on ne suppose pas de temps de diffusion. Elles sont **écartées sans changer leur horodatage**, laissant 17 506 clôtures communes valides. Une fenêtre qui en requiert une retombe sur CUT. Au total, l’aire est disponible sur **4 337/4 415** origines en 2020 S2 et **8 574/8 759** en 2021, l’écart comprenant aussi d’autres lacunes aux extrémités.

|  | 2020 S2 | 2021 |
| --- | ---: | ---: |
| CUT BTC/USD Bitstamp | 57,451 % | 53,813 % |
| Résumé Binance sans aire | 57,623 % | 53,606 % |
| Aire orientée | 57,312 % | 53,711 % |
| Aires non signées | 57,144 % | 53,857 % |
| Aire avec ETH déphasé | 57,725 % | 53,877 % |

L’aire change les descripteurs sur toutes les fenêtres actives vs déphasage, mais elle ne l’améliore pas : IC95 de l’écart [−1,018 ; +0,178] et [−0,546 ; +0,210] points. Face à CUT : 68 réparations/76 dégradations puis 106/115. Deux points synchrones définissent un déplacement conjoint, pas l’ordre réel des ticks au sein de l’heure. Les scores ne valident donc pas l’aire comme prédicteur directionnel.

Rejouer au checkout avec `PYTHONPATH=. python check.py <squelette graphe H1 épinglé> pins.txt <dossiers des zips et .CHECKSUM>`. Aucun niveau, trafic privé ou sortie au cas par cas publié. Réserve fermée.