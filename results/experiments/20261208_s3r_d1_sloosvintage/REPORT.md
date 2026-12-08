# D1-386 · SLOOSVINTAGE : la date du tableau de crédit diffère du mois de l’enquête

Trois éditions 2020 de l’enquête SLOOS de la Fed. La date de mise à jour est identique dans la synthèse et le tableau qu’elle lie ; dans les trois cas, elle tombe le mois suivant celui de l’enquête. Le signal est la **part nette des banques répondantes** disant resserrer les critères de crédit commercial et industriel, pas la variation du volume de prêt.

| Mois de l’enquête | Date imprimée | Grandes/moyennes entreprises | Petites entreprises |
|---|---|---:|---:|
| [Avril](https://www.federalreserve.gov/data/sloos/sloos-202004-table-1.htm) | 4 mai 2020 | 41,54 % (65 banques) | 39,68 % (63) |
| [Juillet](https://www.federalreserve.gov/data/sloos/sloos-202007-table-1.htm) | 3 août 2020 | 71,23 % (73) | 70,00 % (70) |
| [Octobre](https://www.federalreserve.gov/data/sloos/sloos-202010-table-1.htm) | 9 novembre 2020 | 37,68 % (69) | 31,34 % (67) |

Tous les pourcentages de catégories du tableau sont reconstruits à 0,05 point près à partir des effectifs. Les dénominateurs changent, et il ne s’agit pas d’un panel fixe. Ne pas injecter la donnée au mois de l’enquête : les pages donnent une date de mise à jour, pas une heure ou une preuve que leur premier état n’a jamais changé. Trois éditions seulement, pas de test BTC.

[Protocole](PROTOCOL.md), [code](../../../research/s3r_d1/sloosvintage_d1_386.py), [empreintes et agrégats](metrics.json). Deux répliques identiques ; `python research/s3r_d1/sloosvintage_d1_386.py` nécessite les six pages en cache. Réserve fermée.
