# CFTC : vérifier la disponibilité historique du positionnement sur l'or

Hypothèse : une variation du positionnement net des gestionnaires sur les contrats d'or, en ratio de l'intérêt ouvert, peut compléter les tokens BTC à J+1. C'est un indicateur de régimes lent, pas une observation intrajournalière ni un flux d'ordres sur BTC.

Test de qualification sur le code marché CFTC 088691 (or COMEX), format désagrégé futures-only d'après la colonne de l'index officiel. Ne pas mélanger le format futures-et-options ; le libellé de la page HTML peut prêter à confusion, donc contrôler à la fois la colonne de l'index, le chemin et la concordance avec le fichier annuel futures-only.

| Date d'observation | Managed Money long | Short | Open interest | (Long−Short)/OI |
|---|---:|---:|---:|---:|
| [21 décembre 2021](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/other_sf122121.htm) | 124 120 | 52 372 | 500 846 | 14,325 % |
| [28 décembre 2021](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/other_sf122821.htm) | 130 389 | 46 726 | 508 912 | 16,440 % |

Les positions nettes passent de 71 748 à 83 663, soit 2,114 points rapportés à l'intérêt ouvert. Les variations brutes long/short imprimées dans le second extrait (+6 269 et −5 646) recoupent les deux niveaux. Ce contrôle vérifie les valeurs, pas l'arrivée des données.

D'après la [FAQ officielle, questions 5–6](https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm), la publication est généralement le vendredi à 15 h 30 New York pour les observations du mardi, avec exceptions de jours fériés ; l'autorité dit ne pas mettre à jour les données historiques déjà publiées. Elle ne fournit pas de calendrier exhaustif des anciennes publications via cette FAQ. Les [pages datées](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalViewable/index.htm) et les en-têtes sont des dates d'observation, pas des dates de première disponibilité. Le 28 décembre 2021 n'est donc pas automatiquement exploitable avant le 1er janvier ; ne pas le joindre à la réserve ni à des prévisions historiques en supposant une heure.

Avant un backtest : corroborer les heures par annonces datées ou snapshots contemporains et vérifier le champ code/format contre l'archive annuelle. Exclure les semaines d'horodatage non qualifié ; une jointure à retard fixe plus long serait seulement une sensibilité distincte, non une preuve de disponibilité. Tester le niveau et la variation du ratio séparément, sur jours appariés avec TWIN, et regrouper l'incertitude par semaine puisqu'une valeur est maintenue sur plusieurs jours. Aucun score de BTC ne découle de cet audit.

## Contrôle complémentaire

La [version longue du 21 décembre](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/other_lf122121.htm) confirme explicitement **Futures Only**, code 088691, et le rapprochement complet des trois champs (intérêt ouvert, long et short Managed Money). Cette concordance précise l'identité de la série malgré le titre HTML ambigu. Le [ZIP annuel officiel 2021](https://www.cftc.gov/files/dea/history/fut_disagg_txt_2021.zip) était référencé, mais la requête du cloud a été refusée (HTTP 403). La comparaison annuelle et les dates de première disponibilité restent donc non vérifiées ; aucun backtest.
