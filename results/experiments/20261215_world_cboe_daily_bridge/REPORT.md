# WORLD · Une archive Cboe datée prolonge la piste au-delà d’octobre 2019

Les [statistiques quotidiennes de Cboe](https://www.cboe.com/markets/us/options/market-statistics/daily) disposent de fichiers JSON datés sur `cdn.cboe.com/data/us/options/market_statistics/daily/<date>_daily_options`. Quatre réponses distinctes récupérées : **7 octobre 2019, 16 mars 2020, 18 juin et 30 décembre 2021**. Le 3 et le 4 octobre 2019 ont renvoyé 403 ; ce n’est ni une preuve de marché fermé ni une preuve que les archives se recollent. Les quatre fichiers accessibles réconcilient chaque total et chaque ratio à l’arrondi, et la somme action/indice/ETP pour les volumes et l’intérêt ouvert. Échantillon de qualification seulement, aucune couverture continue déduite.

La notice Cboe distingue le volume du jour et **l’intérêt ouvert à la clôture du précédent jour de cotation** pour les dates historiques antérieures au changement du 14 décembre 2026. Pour l’horizon pré-2022, garder cette observation précédente, sans déplacer rétroactivement une information vers sa date de calcul. Aucun des quatre JSON n’embarque une première heure de publication vérifiable. Prochaine étape : mois bornés et contrôle des calendriers ; ne pas recoller aux CSV par simple nom de série.

Rejeu `python check.py <dossier JSON datés>`. Données sous termes Cboe, non redistribuées ; aucun score, aucune réserve.
