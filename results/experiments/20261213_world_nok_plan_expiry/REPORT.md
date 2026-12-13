# WORLD · Le programme NOK a une date d’expiration distincte de l’annonce

Suite à [PETROCROWN](../20261208_s3r_d1_petrocrown/REPORT.md), deux parutions initiales et la révision de novembre 2020 sont attestées sur les communiqués d’origine. Heure affichée interprétée en Europe/Oslo, soit UTC+1 aux trois dates ; l’heure de réception n’est pas attestée.

| Publication | Heure UTC | Programme annoncé | Première origine D1 après +1 h |
|---|---:|---|---|
| [30 oct. 2020](https://www.norges-bank.no/en/news-events/news/Press-releases/2020/2020-10-30-foreign-exchange-transactions/) | 09 h | Vente de devises équivalente à 1 600 M NOK/j en novembre | 31 oct. 00 h |
| [23 nov. 2020](https://www.norges-bank.no/en/news-events/news/Press-releases/2020/2020-11-23-fx/) | 08 h | 500 M/j à compter du 23 nov. | 24 nov. 00 h |
| [30 nov. 2020](https://www.norges-bank.no/en/news-events/news/Press-releases/2020/2020-11-30-fx/) | 09 h | 500 M/j en décembre **jusqu’au 11 inclus** | 1 déc. 00 h |

La révision réduit l’ampleur de **68,75 %**. Le [tableau rétrospectif](https://www.norges-bank.no/en/topics/statistics/foreign-exchange-transactions-daily/) garde −1 600* pour novembre et −500 pour décembre : il ne code pas le changement du 23 novembre ni le dernier jour d’application de l’annonce de décembre. Un état naïf étendrait le montant à 20 jours calendaires de décembre au-delà du dernier jour spécifié ; ces jours ne sont pas 20 séances d’exécution. Le token doit séparer annonce connue, programme actif et programme expiré, sans assimiler expiration à flux nul observé. Pour un futur témoin, compter les annonces indépendantes et comparer état/première révision à âge et disponibilité égaux. Pas de données d’exécution, de jointure BTC, de fit ni réserve.