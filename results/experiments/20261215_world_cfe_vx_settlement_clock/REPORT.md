# WORLD — Conserver trois horloges distinctes pour le VIX et ses dérivés

Un champ appelé « VIX close » ne suffit pas pour joindre plusieurs marchés. Le règlement quotidien des futures VX/VXM, la valeur indicative des options et le VIX spot sont trois mesures distinctes. La décision CFE 20-028 sépare la clôture régulière de l’instant de référence du règlement. Le [bulletin d’implémentation](https://cdn.cboe.com/resources/release_notes/2020/Update-Adjustment-of-Daily-Marking-and-Settlement-Price-Ref-Time-for-Prop-Index-Prods-.pdf) annonce le passage de 15 h 15 à 15 h Chicago le 26 octobre 2020, sans raccourcir de quinze minutes la séance régulière non-TAS. Le prix quotidien est diffusé après confirmation, généralement avant 15 h 15 selon le même bulletin, pas forcément à 15 h. Le fichier d’options indicatif est annoncé au plus tard à 15 h 30 pour le prix de référence de 15 h ; il ne remplace ni le prix final OCC ni le spot VIX.

| Séance exemple | Référence VX UTC | Fin de séance régulière VX UTC |
|---|---:|---:|
| 2020-10-23 (ancien horaire) | 20:15 | 20:15 |
| 2020-10-26 (nouvel horaire) | 20:00 | 20:15 |
| 2020-11-02 (nouvel horaire) | 21:00 | 21:15 |
| 2020-11-27 (séance écourtée) | 18:00 | 18:15 |
| 2021-01-25 (VWAP introduit) | 21:00 | 21:15 |

Le [calendrier spécial Thanksgiving 2020](https://cdn.cboe.com/resources/schedule_update/2020/CFE-Modified-Trading-Hours-for-Thanksgiving-Holiday-2020.pdf) confirme la fin régulière à 12 h 15 Chicago le 27 novembre, avec échanges de la séance fériée du 26 compensés au 27. Un jour calendaire avec échanges ne constitue donc pas une seconde observation quotidienne du règlement. Au 25 janvier 2021, l’[annonce CFE mise à jour](https://cdn.cboe.com/resources/release_notes/2020/Update-VWAP-Calculation-for-VX-Futures-Daily-Settlement-Prices.pdf) introduit un premier niveau de calcul pondéré par le volume sur les 30 secondes précédant la référence, avec condition de volume ; la [certification 21-001](https://cdn.cboe.com/resources/regulation/rule_filings/pending/2021/21-001-Daily-Settlement-VWAP.pdf) documente la hiérarchie. Les exécutions VX/VXM sont mises à l’échelle et le règlement VXM reprend celui du VX d’échéance identique : les deux règlements ne sont pas deux confirmations indépendantes.

**Conséquence TRAME :** ne pas joindre le prix de règlement à 20 h/21 h UTC seulement parce que l’heure de référence tombe sur une frontière. Une garde d’une heure peut servir de stress, pas de preuve de réception. Sans journal ou publication datée, pas de validation H+1. Distinguer régime de calcul, jour de négociation et calendrier UTC. Aucun prix ou score n’a été utilisé ; dates d’implémentation d’après les sources citées, pas des reçus observés.

[Protocole](PROTOCOL.md) · [Conversions](metrics.json) · `node check.js`.
