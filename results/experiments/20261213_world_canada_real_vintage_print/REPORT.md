# WORLD — Canada : édition d’époque, date de couverture et écart de maturité

Vérification locale du [bulletin papier de la Banque du Canada](https://www.bankofcanada.ca/wp-content/uploads/2017/02/wfs240217.pdf#page=1) : la **couverture bilingue imprimée donne le 24 février 2017**, cohérente avec le fichier wfs240217, malgré un titre indexé au 23. Le rendement du 22 apparaît page 5 dans les lignes du mercredi et du dernier jour disponible. Ne pas traiter la date d’observation ni le titre indexé comme date de diffusion du bulletin. Aucun instant réseau historique n’est attesté. En l’absence d’autre source, ne pas admettre cette édition à J+1 avant après la fin de la date locale imprimée ; première origine quotidienne UTC suivante avec règle stricte : **26 février 00:00 UTC**. Ce n’est pas une preuve que les rendements étaient inconnus avant le bulletin.

| Mercredi d’observation | Rendement réel long | Nominal long | Nominal 10 ans | Écart long nominal–réel | Écart nominal 10 ans–réel long, à rejeter comme compensation 10 ans |
|---|---:|---:|---:|---:|---:|
| 1 fév. | 0,65 % | 2,41 % | 1,76 % | 176 pb | 111 pb |
| 8 fév. | 0,57 % | 2,29 % | 1,62 % | 172 pb | 105 pb |
| 15 fév. | 0,72 % | 2,46 % | 1,78 % | 174 pb | 106 pb |
| 22 fév. | 0,70 % | 2,42 % | 1,71 % | 172 pb | 101 pb |

Le faux appariement change le niveau de **65 à 71 pb** ici. Même l’écart « long−long » n’est qu’un proxy : les titres sous-jacents peuvent avoir différentes durées et primes. Les observations du 15 et du 22 concordent au centième de point avec le [bulletin du 24 mars](https://www.bankofcanada.ca/wp-content/uploads/2017/03/wfs240317.pdf#page=5), sans démontrer l’absence de petites révisions ni la première heure publique. Le 20 février, la ligne des jours les plus récents est non renseignée dans l’édition de février : ne pas traiter le vide comme rendement 0. La consultation du [point Valet restreint](https://www.bankofcanada.ca/valet/observations/V39057/json?start_date=2017-02-01&end_date=2017-02-09) n’a pas rendu de contenu via la consultation hébergée ; cela ne prouve pas l’absence de l’API ou l’inexistence des valeurs.

Suite : compter des éditions originales utilisables et recouper le même code via un accès autorisé au fichier Valet. Pour un éventuel J+1, comparer niveau/variation du taux réel local à la référence américaine sur support commun et avec des horloges distinctes ; jamais de faux 10 ans canadien. Aucun score BTC ni réserve ouverte.
