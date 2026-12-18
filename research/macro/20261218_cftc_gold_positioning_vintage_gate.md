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

## Horodatage et versions : cas à exclure des jointures naïves

Conserver séparément : date d'observation, date affichée de mise à jour de la page, date de sortie annoncée ou corroborée, horodatage de disponibilité des **octets retenus**, et identifiant de version. Une date de pied de page ne prouve ni l'heure ni la première diffusion d'une valeur. Les situations suivantes sont des tests de **rejet** de jointures non qualifiées, pas des dates exactes d'admission.

- Les deux pages longues affichent [mise à jour le 27 décembre 2021](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/other_lf122121.htm) pour l'observation du 21 et [le 3 janvier 2022](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2021/futures/other_lf122821.htm) pour celle du 28. N'admettre aucune heure sur ce seul indice. La version actuellement archivée pour le 28 reste hors de l'évaluation antérieure au 1er janvier ; la réserve n'a pas été consultée. Le fait que les dates coïncident avec les annonces ICE Brent ne leur donne pas la même heure.
- La [CFTC a annoncé un rattrapage](https://www.cftc.gov/PressRoom/PressReleases/7864-19) après la suspension des publications : retour prévu le 1er février pour les observations du 24 décembre, puis cadence mardi/vendredi. Dix pages longues indépendamment vérifiées donnent **7 à 39 jours** de délai observation → date de mise à jour, médiane **22,5** :

| Observation | Pied de page « Updated » |
|---|---|
| [2018-12-24](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2018/futures/other_lf122418.htm) | 2019-02-01 |
| [2018-12-31](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2018/futures/other_lf123118.htm) | 2019-02-05 |
| [2019-01-08](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/other_lf010819.htm) | 2019-02-08 |
| [2019-01-15](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/other_lf011519.htm) | 2019-02-12 |
| [2019-01-22](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/other_lf012219.htm) | 2019-02-15 |
| [2019-01-29](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/other_lf012919.htm) | 2019-02-19 |
| [2019-02-05](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/other_lf020519.htm) | 2019-02-22 |
| [2019-02-12](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/other_lf021219.htm) | 2019-02-26 |
| [2019-02-19](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/other_lf021919.htm) | 2019-03-01 |
| [2019-02-26](https://www.cftc.gov/sites/default/files/files/dea/cotarchives/2019/futures/other_lf022619.htm) | 2019-03-05 |

- Séparer cette rupture de calendrier du problème de version : les [avis historiques CFTC](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm) indiquent que les positions or COMEX 088691 du **26 mars 2019**, initialement publiées le 29 mars, ont été **complétées le 3 avril**. Ne pas injecter la version complétée dans les prévisions antérieures au complément. Sans version originale authentifiée ou horodatage de l'édition visée, mettre ce cas en quarantaine. L'avis explicite est plus précis ici que la FAQ générale sur les séries historiques.
- La [réforme publiée en 2026](https://www.cftc.gov/PressRoom/PressReleases/9336-26) change le rythme après la période étudiée ; ne pas appliquer sa cadence à 2017–2021.

Les [cas machine](20261218_cftc_gold_clock_fixtures.json) ne contiennent ni prix ni étiquettes : disponibilités exactes volontairement nulles. Avant tout score, établir une table qualifiée de versions ; conserver une ancienne valeur seulement si sa version était réellement connue, avec son âge explicite. Sinon exclure ces origines (même cohorte de comparaison pour TWIN). Ne jamais combler un trou par la valeur d'une observation future. Aucun backtest ni nouveau signal.
