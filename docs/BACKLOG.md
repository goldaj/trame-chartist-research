# Backlog TRAME — maintenance et reprise scientifique

Au 29/11/2026. P1 = important pour fiabilité, P2 = utile avant prochaine campagne, P3 = piste ultérieure. Aucun item scientifique n'autorise à lui seul un lancement.

| ID / priorité | Statut | Travail et critères d'acceptation |
|---|---|---|
| TECH-01 P1 | Fait | Synthèse README/AGENTS/STATUS, archive des anciens ordres, index résultats, main comme référence. |
| TECH-02 P2 | Différé par décision propriétaire | Identité/provenance données : contrôler empreintes à l'entrée de tous les runners, distinguer cohortes privées/publiques et refuser attribution incorrecte ; tests falsification. Ne pas toucher aujourd'hui. |
| TECH-03 P1 | Partiel | Récupérer archives historiques auprès de l'agent/poste qui les possède (S3.1G et autres runs ; voir results/README). Vérifier hashes des fichiers décompressés, ne pas inventer ni relancer pour combler les trous. Règle d'archivage des futures campagnes obligatoire ; modèle et vérificateur local disponibles. |
| TECH-04 P2 | Partiel | S3.1F/G corrigés, contrôle Git propre mutualisé. Finaliser la traçabilité des autres runners/checkpoints historiques : state hash final, environnement et code propre, compatibilité des panels, test de rejet d'une empreinte altérée. Ne pas réécrire les preuves V1. |
| TECH-05 P2 | Fait | CI globale, 47 workflows historiques archivés ; [run 46293363647](https://github.com/goldaj/trame-chartist-research/actions/runs/46293363647) sur `50ad96b` : 254 tests, 21/21 suites, aucun échec. Un test réel D1 exclu intentionnellement. Maintenir les campagnes en archive. |
| TECH-06 P2 | Différé | Audit complet contradictoire anti-fuite (timestamps, normalisation, origine, chevauchements, M1, données tardives). Tests adversariaux ; aucun holdout ouvert. |
| TECH-07 P3 | Fait | 32 branches secondaires vérifiées sans commit exclusif puis supprimées par le propriétaire ; seule main subsiste selon l'API GitHub. Aucun merge, tag ou suppression par l'agent. |
| SCI-01 P1 | Pause | S3.1H calibration, robustesse et sampling M1 (stride 60, plafonds de réservoir, régimes). Protocole et audit sans réoptimiser MONITOR ; mesurer dispersion et incertitude temporelle. |
| SCI-02 P1 | Pause | Protocole confirmatoire préenregistré avant toute nouvelle validation. Choisir une période véritablement indépendante, modèle/critères/témoins gelés et traitement de la multiplicité ; ne pas ouvrir 2026 sans autorisation explicite. |
| SCI-03 P2 | Pause | S3.2 patches G4, grammaires structurées G5, puis G6–G8 si justifiés. Même temps d'historique, causalité, budgets, baseline continue et métriques sens/amplitude. [Roadmap historique](../research/token_grammar/ROADMAP_20261026.md). |
| SCI-04 P2 | Pause | S4 capacité/profondeur, A4 Mamba GPU réel, A6 modèles temporels préentraînés et [LFM3](RESEARCH_IDEA_LOCAL_TRI_HYBRID_LFM3_20261103.md) : réévaluer état de l'art, licences, matériel, budget et qualité comparables. Pas de gain promis. |
| SCI-05 P2 | Pause | A7.5/6/7 : compléter robustesse/test indépendant/multi-actifs (or, indices, forex, actions, matières premières), disponibilité et droits de données. |
| SCI-06 P3 | Bloqué scientifiquement | Predictive v1 P1–P4 : uniquement après critères scientifiques satisfaits ; aucun trading réel. |

Les tâches techniques ne valent pas autorisation de reprendre les campagnes. Mettre à jour cette table avec preuve, SHA, résultat, limites et décision à chaque reprise.
