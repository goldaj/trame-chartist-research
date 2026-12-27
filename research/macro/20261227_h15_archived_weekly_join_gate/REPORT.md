# Éditions H.15 archivées : 64/64 taux 10 ans appariés, mais pas de preuve de première réception

[Protocole avant acquisition](PROTOCOL.md) · [Code](runner.py) · [Agrégats](metrics.json). Huit URLs de releases H.15 de début de trimestre 2015–16 préfixées ; sept réponses valides, une HTTP 404 (03/10/2016). Aucun remplacement de date ni nouvelle tentative. Pour chaque édition, titre daté et cinq colonnes quotidiennes explicites vérifiés ; lignes nominale et inflation-indexed distinctes. Les colonnes de moyenne hebdomadaire/mensuelle sont exclues.

| Édition H.15 | Jours appariés | Nominal identique | Réel identique | Écart nominal−réel identique | Délai en jours |
|---|---:|---:|---:|---:|---|
| [20150105](https://www.federalreserve.gov/releases/h15/20150105/) | 4 | 4 | 4 | 4 | 3–7 |
| [20150406](https://www.federalreserve.gov/releases/h15/20150406/) | 5 | 5 | 5 | 5 | 3–7 |
| [20150706](https://www.federalreserve.gov/releases/h15/20150706/) | 4 | 4 | 4 | 4 | 4–7 |
| [20151005](https://www.federalreserve.gov/releases/h15/20151005/) | 5 | 5 | 5 | 5 | 3–7 |
| [20160104](https://www.federalreserve.gov/releases/h15/20160104/) | 4 | 4 | 4 | 4 | 4–7 |
| [20160404](https://www.federalreserve.gov/releases/h15/20160404/) | 5 | 5 | 5 | 5 | 3–7 |
| [20160705](https://www.federalreserve.gov/releases/h15/20160705/) | 5 | 5 | 5 | 5 | 4–8 |
| 20161003 | indisponible (404) | — | — | — | — |

32 dates conjointes et 64 valeurs nominales/réelles au total, toutes concordantes avec les XML Treasury actuels des années 2014–16 aux empreintes épinglées. Trois dates fériées (1 janvier 2015, 3 juillet 2015, 1 janvier 2016) avec deux cellules vides, aucune imputation, pas de mesure cotée manquante dans les XML **pour les dates comparées**. Les deux exécutions donnent le même SHA256 `b641853375132816591571bab53b0f038bf1ae5d2d8ae89b1a0703b949a3e587`.

**Ce qui avance réellement :** ce sous-lot donne sept éditions datées de documents publiés où les chiffres 10 ans concordent, donc un moyen de fixer une date documentaire de publication au plus tard dans le document daté. Mais les données du tableau sont des rendements de 3 à 8 jours calendaires antérieurs à l'édition ; la plus récente édition n'est pas nécessairement la première diffusion par Treasury, et ni la date d'édition ni la concordance ne prouvent le moment réel du reçu au jour de cotation. Ne pas utiliser rétroactivement les valeurs comme observations disponibles plus tôt. Le précédent contrôle a trouvé une révision historique du 7 ans, ce résultat ciblé sur le 10 ans ne l'annule pas. Aucun score prédictif, aucune jointure BTC, aucun accès réserve. Les autres années et les éditions quotidiennes demandent un protocole distinct si une archive existe ; cette comparaison ponctuelle ne certifie pas le corpus étendu.
