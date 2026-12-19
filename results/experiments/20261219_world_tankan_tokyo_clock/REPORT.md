# Au Japon, l'annonce Tankan de 8 h 50 tombe la veille en UTC
[Protocole](PROTOCOL.md). Les éditions officielles de la Banque du Japon [septembre](https://www.boj.or.jp/en/statistics/tk/gaiyo/2021/tka2109.pdf#page=1) et [décembre](https://www.boj.or.jp/en/statistics/tk/gaiyo/2021/tka2112.pdf#page=1) portent un embargo à 08 h 50 heure du Japon, soit respectivement **30 septembre 23 h 50 UTC** et **12 décembre 23 h 50 UTC**. Les premiers points horaires et journaliers UTC possibles sont les mêmes : **1er octobre 00 h** et **13 décembre 00 h**, seulement 10 minutes après l'embargo, sans preuve de réception effective. Conversion ISO : `2021-09-30T23:50:00.000Z et 2021-12-12T23:50:00.000Z`.

| Conditions des grandes entreprises | Réalisé septembre | Projection septembre pour la suite | Réalisé décembre | Δ vs réalisé / projection |
|---|---:|---:|---:|---:|
| Industrie manufacturière | 18 | 14 | 18 | 0 / +4 |
| Hors industrie manufacturière | 2 | 3 | 9 | +7 / +6 |

Le solde « favorables moins défavorables » de l'enquête n'est pas un niveau de production. Il permet de définir un écart par rapport à ce que les entreprises avaient prévu, distinct d'une surprise de consensus financier. Éviter la jointure sur le mois d'enquête et la conversion UTC naïve; conserver une marge ou laisser la valeur indisponible si le reçu réel à 00h est inconnu. Aucune réserve ni score.