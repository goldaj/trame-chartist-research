# Consignes actives — TRAME

Au 29 novembre 2026. Lire [état](docs/STATUS.md), [backlog](docs/BACKLOG.md), [résultats](results/README.md) et [tests](docs/TESTING.md). Les consignes antérieures sont archivées ; si conflit, ce document et les décisions récentes du propriétaire priment. Les protocoles scientifiques gelés restent intacts.

- Branche unique de référence : `main`. Les 32 anciennes branches ont zéro commit exclusif au contrôle du 29/11 ; le propriétaire les a supprimées et l'API GitHub confirme que main est seule. Ne pas les recréer ni fusionner d'anciens fichiers pour la forme.
- Maintenance technique et documentaire permise. Recherche en pause : aucune campagne BTC, téléchargement de corpus, GPU ou réoptimisation automatique sans nouvelle autorisation. Ne pas ouvrir les cibles 2026, ni réutiliser 2022–2025 pour sélectionner des variantes. Les tests de non-régression utilisent des fixtures, pas une campagne de marché.
- Ne pas modifier silencieusement les expériences historiques, leurs résultats ou les partitions. Toute nouvelle hypothèse a son protocole versionné, témoins, budgets, métriques, dates et limites AVANT exécution. Distinguer test technique, entraînement réel exploratoire, validation confirmatoire.
- Toute future campagne conserve commande, commit propre, environnement, cohortes, provenance, paramètres/graines, hashes initiaux et finaux/checkpoints, sorties par cas et résultats négatifs dans le dispositif [results/](results/README.md). Ne jamais inventer des preuves manquantes ni qualifier une CI verte de preuve financière.
- Ne jamais publier prix privés, secrets, poids ou données sous droits non vérifiés ; choisir le stockage privé si nécessaire. Pas de connexion/ordre Hyperliquid, pas de PnL fictif ; frais ignorés dans les études historiques à la demande du propriétaire, sans conclusion de rentabilité.
- Après changement : tests appropriés, résultats réellement observés, journal et backlog à jour. Signaler les tâches non exécutées et les blocages. Ne pas redémarrer les recherches de sa propre initiative.

Anciennes consignes : [archive d'octobre](docs/archive/2026-10/AGENTS-original.md).
