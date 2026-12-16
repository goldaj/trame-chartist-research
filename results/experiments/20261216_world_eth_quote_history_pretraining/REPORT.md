# WORLD — Échauffement ETH antérieur à 2020 possible, mais selon la paire et le mois

Contrôle de huit [archives mensuelles officielles](https://github.com/binance/binance-public-data), SHA-256 fournisseur vérifiés. Les nombres ci-dessous sont des clôtures horaires complètes (horodatage de fin attendu), pas des heures d’exécution en continu.

| Mois | ETH/BTC | ETH/USDT | Contrôle |
|---|---:|---:|---|
| Août 2017 | 744 | 356 | ETH/USDT débute à l’ouverture du 17 août 04:00 UTC dans ce fichier et a 355 heures avec échanges |
| Décembre 2019 | 744 | 744 | Toutes avec échanges ; une chauffe de 30 jours est matériellement possible |
| Janvier 2020 | 744 | 744 | Continuité calendaire avec décembre 2019 |
| Décembre 2021 | 743 | 743 | Exclure la bougie ouverte 24 décembre à 04:00 UTC dans les deux paires : horodatage de fin incomplet |

Le dernier mois avait d’abord été entièrement rejeté par le contrôle strict ; le contrôle documenté sait à présent écarter une ligne tronquée sans perdre le reste. Aucun cours supprimé n’est extrapolé. Les horloges sont celles de l’archive, sans reçu historique. ETH/USDT n’a pas BTC au dénominateur mais garde la composante USDT ; il n’est pas assimilé à ETH/USD. Échauffement décembre 2019 à proposer à H+1 sans changer les dates du [premier essai](../20261216_h1_eth_relative_lead_tokens/REPORT.md). Les mois intermédiaires ne sont pas attestés par cet échantillon, et aucune direction n’a été testée ici.

Rejeu `python check.py`, téléchargement borné aux huit archives figurant dans le manifeste. Aucun cours individuel publié.
