# J+1 : l'inventaire Binance disponible ne couvre pas assez d'erreurs

**46 journées d'archives locales** Binance BTCUSDT agrégées en 2019, dont **43 jeudis**. Le contrôle n'ouvre aucune transaction : il donne un plafond volontairement généreux qui suppose toutes les origines disponibles, toute direction corrigeable et aucune nouvelle erreur. Référence **TWIN 54,521 %**, 1 826 dates identiques, sentinelle UTC vérifiée.

| Origine active | Dates | Erreurs TWIN accessibles (baisse/hausse) | Plafond |
|---|---:|---:|---:|
| Premier minuit après l'archive | 46 | 1 / 26 | 55,902 % |
| Une journée plus tard | 46 | 2 / 16 | 55,453 % |
| Deux jours plus tard | 46 | 6 / 16 | 55,690 % |
| Union des trois | 134 | 9 / 55 | **57,852 %** |

Le faible nombre de baisses et la concentration en jours de semaine empêchent d'interpréter le résultat comme un échantillon de régimes divers. Si la grammaire n'agit que sur cet inventaire et jusqu'à deux jours après chaque archive, **60 % est hors d'atteinte même avec une sélection parfaite**. Cela ne réfute pas un mécanisme sur archives continues ; prioriser la couverture horodatée de dates variées plutôt que l'optimisation sur les jeudis existants. La mesure n’autorise pas à faire durer une donnée pour gagner artificiellement des occasions.

Deux rejeux identiques. [Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). `python run.py <TWIN.npz> <dossier archives publiques Binance>`. Aucun fit, prix ou résultat par cas ni réserve.
