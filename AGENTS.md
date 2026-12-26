# Consignes actives — TRAME

Mis à jour le 10 décembre 2026. Lire [état](docs/STATUS.md), [backlog](docs/BACKLOG.md), [résultats](results/README.md) et [tests](docs/TESTING.md). Les consignes antérieures sont archivées ; si conflit, ce document et les décisions récentes du propriétaire priment. Les protocoles scientifiques gelés restent intacts.

- Branche unique de référence : `main`. Les 32 anciennes branches ont zéro commit exclusif au contrôle du 29/11 ; le propriétaire les a supprimées et l'API GitHub confirme que main est seule. Ne pas les recréer ni fusionner d'anciens fichiers pour la forme.
- Maintenance technique et documentaire permise. Le propriétaire a repris les recherches TRAME le 10 décembre, dans le périmètre exploratoire décrit par [l’état](docs/STATUS.md) : sur le cloud du Dot uniquement, pas de GPU ni d'ordres, pas de sélection ni accès à la réserve 2022–2026. Une nouvelle campagne hors de ce périmètre demande son accord. Les tests de non-régression utilisent des fixtures. Pour un nouvel ajustement D1 à bases intrajournalières, appliquer le [précontrôle UTC local](docs/TESTING.md#précontrôle-local-des-fenêtres-d1-utc).
- La reprise autorisée suit **S3-R / SCI-00**, [nouveau cycle de recherche sur les langages chartistes](research/token_grammar/NEXT_RESEARCH_CYCLE.md). Repartir des hypothèses de segmentation, alphabet, syntaxe et décodage, pas d'une optimisation de G2. Rejouer le cycle scientifique complet pour les candidats, à information/budget comparables, avec références historiques et témoins simples. Ne pas augmenter la taille des modèles ni privilégier une architecture avant d'avoir qualifié les représentations. Le plan est une priorité de reprise, pas une autorisation d'exécution.
- Ne pas modifier silencieusement les expériences historiques, leurs résultats ou les partitions. Toute nouvelle hypothèse a son protocole versionné, témoins, budgets, métriques, dates et limites AVANT exécution. Distinguer test technique, entraînement réel exploratoire, validation confirmatoire.
- Toute future campagne conserve commande, commit propre, environnement, cohortes, provenance, paramètres/graines, hashes initiaux et finaux/checkpoints, sorties par cas et résultats négatifs dans le dispositif [results/](results/README.md). Ne jamais inventer des preuves manquantes ni qualifier une CI verte de preuve financière.
- Ne jamais publier prix privés, secrets, poids ou données sous droits non vérifiés ; choisir le stockage privé si nécessaire. Pas de connexion/ordre Hyperliquid, pas de PnL fictif ; frais ignorés dans les études historiques à la demande du propriétaire, sans conclusion de rentabilité.
- Après changement : tests appropriés, résultats réellement observés, journal et backlog à jour. Signaler les tâches non exécutées et les blocages. Ne pas redémarrer les recherches de sa propre initiative.

Anciennes consignes : [archive d'octobre](docs/archive/2026-10/AGENTS-original.md).

## Socle commun des agents — pilote

Si disponible via un accès autorisé, utiliser les skills communs research-protocol, scientific-validation et agent-handoff. Les consignes TRAME, protocoles gelés et restrictions de campagne priment. Aucun accès à la réserve ni nouvelle expérience n'est autorisé par cette intégration. Ne pas publier le contenu du référentiel privé ; signaler son indisponibilité.


## GOLD-R&D — cadre scientifique commun

Appliquer GOLD-R&D en complément des protocoles TRAME, sans changer les partitions, références, réserves, restrictions de campagne ni critères gelés. Priorité aux skills research-protocol, statistical-analysis, scientific-validation, data-provenance-audit et independent-replication. Les règles scientifiques locales priment ; signaler tout accès indisponible au référentiel privé. Cette intégration documentaire n'autorise aucune nouvelle expérience.

## Contrôle facultatif · Vérifier la parité des scores et préserver deux transcriptions gelées

Lire [le journal](docs/CHATGPT_PROJECT_HISTORY.md) et [le guide de reproduction](PROJECT_TOOLKIT.md). Conserver le témoin local autonome et vérifier la parité avant de modifier la révision du toolkit.
