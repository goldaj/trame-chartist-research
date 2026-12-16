# WORLD · Six mois horaires complets de DVOL, trois mois à récupérer séparément

Sur les neuf tranches demandées à l’[API publique Deribit](https://docs.deribit.com/api-reference/market-data/public-get_volatility_index_data), **4 415 des 6 599 heures attendues (66,9 %)** ont été validées dans ce lot. Mai, juillet, août, septembre, novembre et décembre sont complets suivant les bornes du protocole, sans trou, doublon, ligne invalide ni pagination. Avril, juin et octobre n’ont pas abouti à une réponse HTTP dans cette collecte ; **ce ne sont pas des heures déclarées manquantes par Deribit**. L’échantillon d’avril déjà sauvegardé n’est pas compté dans les 4 415 heures de la nouvelle collecte. L’heure de décembre dont la clôture touche le 1er janvier 2022 est exclue.

Le **15 novembre** confirme indépendamment la convention d’étiquetage observée en avril : les quatre valeurs de la bougie journalière concordent avec les heures à partir du début de période, pas avec les deux hypothèses d’étiquette de fin. Le 15 juin répond en quotidien, mais la réagrégation n’est pas possible avec ce téléchargement mensuel incomplet.

Ne pas combler les mois non reçus par interpolation. Prochain pas : récupérer seulement les trois mois restants par demi-mois ou semaines, vérifier les chevauchements et qualifier une hypothèse explicite de délai avant tout backtest. On ne connaît pas la date de réception historique de ces bougies. Aucun modèle et aucune ouverture de réserve.

[Protocole](PROTOCOL.md) · [Code](check.py) (`python check.py dossier_local_non_public`) · [Empreintes et comptes](results.json).
