# D1-824 · MACROSYNC

> Addendum du 9 décembre : [D1-826](../20261209_s3r_d1_m2seamrepair/REPORT.md) vérifie que le format hebdomadaire du 11 février 2021 contenait déjà la mesure mensuelle de janvier. Le périmètre et les résultats de ce rapport restent ceux du panel initial.

**Le token monde compose les éditions connues, pas les événements simultanés.** Les horloges distinctes de [M2, Fed H.6](https://www.federalreserve.gov/releases/h6/) et de [CPI-U, BLS](https://www.bls.gov/bls/news-release/cpi.htm) ne donnent **aucune publication exactement simultanée** dans le lot. Garder la dernière version réellement disponible de chaque côté (au plus 35 jours) fournit **280 jours communs** en 2021 sur le support BTC/ETH/BTC/PAXG, mais seulement **18 couples distincts**, 10 éditions M2 et 9 CPI. L’apprentissage joint d’origine, avant avril 2021 et après purge, ne contient aucun jour avec les deux blocs : le M2 mensuel débute en février, et une édition CPI alors admissible arrive trop tard pour cette coupure. Pas d’ajustement.

| Jointe sur les mêmes historiques | Ce qui change |
|---|---:|
| Antidater M2 à la fin de son mois mesuré | **230 jours** reçoivent une édition M2 pas encore disponible |
| Sur les jours communs aux deux horloges | **149 mots** d’accélération changent |
| Garder l’heure exacte mais écraser M2 avec le millésime de décembre | **35 mots** changent |

Ces tests montrent pourquoi « tout au même instant » veut dire « tout ce que l’on savait à cet instant », pas « tous les chiffres datés du même mois ». Les 280 jours ne créent pas 280 événements. L’option pour un test plus long est de qualifier les premières tables mensuelles publiées dans les communiqués hebdomadaires H.6 antérieurs, en distinguant fréquence de publication et mois de la mesure. Ne pas abaisser le seuil d’éditions, ni remplir les trous CPI. Aucun cours S&P 500 importé dans cet audit.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/macrosync_d1_824.py) · [Agrégats et empreintes](metrics.json). Deux répliques cohérentes. Aucune cible BTC ouverte ni donnée individuelle publiée, réserve 2022–26 fermée.
