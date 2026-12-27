# H+1 : la pile est stable aux amorces testées, mais ne dépasse pas LAST

[Protocole avant fit](PROTOCOL.md) · [Code](runner.py) · [Agrégats](metrics.json). 16 archives horaires Bitstamp, hashes vérifiés ; trois blocs natifs 8760/1464/1464 bougies, remise à zéro sur les deux discontinuités. TRAIN 2018, 2896 heures TEST août–septembre/novembre–décembre 2019 sans traversée de trou. Deux exécutions identiques, SHA256 `dfb2fca04acdfd245ce1e600c12b0f0079029717cb3f70f6a3fa48aa9336dcfd`. Aucun Binance ni réserve. CUT historique non apparié.

| Amorce TRAIN | N TRAIN | LAST | ADJACENT | DEPTH | NESTED | ROLL | LAG |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 15 | 8744 | 55,896 | 55,896 | 55,896 | 55,605 | 55,346 | 55,706 |
| 22 | 8737 | 55,896 | 55,896 | 55,896 | 55,605 | 55,346 | 55,706 |
| 39 | 8720 | 55,896 | 55,896 | 55,896 | 55,605 | 55,346 | 55,706 |

BA en %. **Aucune décision d'aucune règle ne change** après retrait des sept ou vingt-quatre premières origines TRAIN. Orientation LAST reste [1,0] dans les trois bras d'amorce. Ne pas traiter les 18 replays comme 18 grammaires indépendantes : six règles × trois supports. C'est un contraste avec le [renversement J+1 2018](../20261227_d1_nested_range_stack/REPORT.md), pas la preuve que tous les tests H+1 soient robustes au support.

La profondeur 1/2/≥3 est observée 1571/991/334 fois, et la position mère/rolling 8 diffère 1017 fois sur 2896, soit 35,117 %. ADJACENT et DEPTH sont exactement LAST. NESTED change 221 décisions, 105 réparations/116 dommages, BA55,605 % contre 55,896 %, borne −1,090 pp. Il bat ROLL descriptivement +0,259 pp, borne −0,599 ; il perd contre LAG. La plus grande profondeur ou une position différente n'apportent pas ici de meilleur classement directionnel. Aucun repli sur support insuffisant.
  
**Conclusion :** le contrôle d'amorce est utile pour ne pas tirer de conclusion d'un changement d'orientation fortuit ; dans ce test horaire, l'amorce ne masque pas un gain, la famille reste inférieure au témoin. Aucune promotion ni retuning, aucun 60% confirmé. Rejouer `python runner.py Q1Q2 Q3 Q4 MOIS2019` avec archives exactes référencées dans le code. Aucune donnée brute ni prédiction par origine publiée.
