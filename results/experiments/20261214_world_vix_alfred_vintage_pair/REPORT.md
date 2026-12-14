# WORLD — une édition ALFRED peut ne contenir aucun nouveau VIX

Extension de [l'audit des horloges](../20261214_world_vix_term_clock_admission/REPORT.md). Dans les éditions datées ci-dessous, vérifier séparément pour VIXCLS (30 j) et VXVCLS (93 j) le compteur d'observations nouvelles ou révisées et la date de leur valeur finale. Seul un couple avec observations synchrones est comparé ; reporter en pourcentage VIXCLS/VXVCLS−1. Ne pas redistribuer les séries sous droits, ni confondre une date ALFRED avec un horodatage de réception Cboe.

| Édition | Date de la paire observée | Nouvelles/révisées, par série | Écart relatif 30 j / 93 j |
|---|---|---:|---:|
| [2020-03-16](https://alfred.stlouisfed.org/release?rd=2020-03-16&rid=200) | 2020-03-16 | 1 et 1 | +22,14 % |
| [2021-01-15](https://alfred.stlouisfed.org/release?ob=pv&od=desc&rd=2021-01-15&rid=200&t=vix) | 2021-01-15 | 1 et 1 | −10,71 % |
| [2021-06-01](https://alfred.stlouisfed.org/release?ob=pv&od=desc&rd=2021-06-01&rid=200) | **2021-05-28** | **0 et 0** | −18,16 % (paire ancienne) |
| [2021-08-31](https://alfred.stlouisfed.org/release?ob=pv&od=desc&rd=2021-08-31&rid=200&t=stock+market) | 2021-08-31 | 1 et 1 | −19,29 % |
| [2021-09-14](https://alfred.stlouisfed.org/release?ob=pv&od=desc&rd=2021-09-14&rid=200&t=volatility) | 2021-09-14 | 1 et 1 | −13,70 % |

**Admission :** le 1er juin, une jointure à la seule date d’édition inventerait une nouvelle paire avec quatre jours de retard sur la date observée. Ne pas réinitialiser son âge le 1er juin. Les quatre paires fraîches reçoivent par prudence une disponibilité au minuit UTC suivant leur édition. Le cas ancien confirme seulement la valeur telle que montrée le 1er juin ; il ne suffit pas à rétablir sa date initiale. Un compteur « 1 » n’est pas à lui seul un horodatage intrajournalier ou une preuve exhaustive de non-révision. Les quatre éditions visées autour de la rupture de septembre et du raccourcissement de séance de novembre (24/27/28 septembre, 26 novembre) ne sont pas sorties sur les URLs demandées dans ce sondage : aucune conclusion sur leur couverture.

Écart positif pendant le choc du 16 mars et négatif dans les quatre autres instantanés ; échantillon de vérification, pas un test de régime. Étendre via un registre borné avec `observation_date`, `vintage_date`, `usable_from` et compteur par jambe avant tout fit. Aucun BTC, aucun label, aucun score.
