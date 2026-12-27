# Journal de projet TRAME

## 7 décembre 2026 · Cinq découpages et lecture des sous-bougies

À la demande du propriétaire, essai de cinq familles autonomes changeant à la fois les frontières du motif et son décodeur, avec témoins périodiques et retardés. Une sixième expérience examine la géométrie à l'intérieur de la bougie. Les deux exécutions de chaque expérience, les scores indépendants et les tests synthétiques ont été vérifiés. [Résultats](../results/experiments/20261207_boundary_grammars/REPORT.md) · [Sous-bougies](../results/experiments/20261207_boundary_grammars_intrabar/REPORT.md)

Le journal du 24–30 octobre est conservé [sans réécriture](archive/2026-10/CHATGPT_PROJECT_HISTORY.md). Pour les consignes actuelles, lire [AGENTS.md](../AGENTS.md).

## 29 novembre 2026 — consolidation et maintenance
Utilisateur (résumé, non verbatim) : conserver main comme seule branche de travail, synthétiser les docs, préserver les résultats historiques, différer le contrôle de l'identité des données, améliorer la traçabilité et les tests sans relancer les recherches. Le propriétaire prend en charge la suppression des branches historiques. Les 32 branches secondaires ont été vérifiées : zéro commit exclusif face à main 040bf88e45f6cf222dc35df34afb53fa496f0ffb. Aucun merge supplémentaire ni suppression par l'agent.

La référence de reprise est [l'état scientifique](STATUS.md) et le [backlog](BACKLOG.md). Les futurs changements significatifs doivent être notés ici (date, décision, action et limites), sans verbatim privé ni promesse non vérifiée.

Maintenance : commit 2638c82ae418f63bdcea8b441f8eae20ffe13a54 : empreintes de state_dict entraîné S3.1F/G, panels V2, contrôle Git propre et tests de falsification. CI globale et archive des 47 workflows historiques ; pas de campagne lancée. L'état de la CI doit être vérifié au HEAD effectif. Les runners historiques hors F/G et la récupération des artefacts restent au backlog.

Contrôle complémentaire : remplacement du test de convergence D1 par une fixture, cache de données isolé pendant les tests, vérificateur local des fichiers de preuves (taille/SHA-256/chemins). Aucun contrôle renforcé de l'identité des données de marché n'est mis en œuvre par ce changement.

Validation finale du code : [run 46293363647](https://github.com/goldaj/trame-chartist-research/actions/runs/46293363647), SHA 50ad96bcdc0f719027d2c0d044b561e40e8639f6 : 21/21 suites, 254 tests, un test D1 réel volontairement exclu. L'API branches ne retourne que main. L'issue #20 a été actualisée sans relancer la recherche. Aucun artefact historique manquant reconstitué ; contrôles de provenance marché et recherches différés.

## 29 novembre 2026 — prochaine orientation scientifique

Utilisateur (résumé, non verbatim) : la prochaine étape est de recommencer l'ensemble du processus de recherche avec davantage de rigueur, en explorant d'autres façons de découper les courbes et de les traduire en éléments de langage. Capitaliser sur le protocole comparatif existant, comparer et documenter toutes les tentatives pour identifier d'éventuels candidats supérieurs.

Décision : SCI-00 / S3-R devient le premier chantier à la reprise. Le [plan](../research/token_grammar/NEXT_RESEARCH_CYCLE.md) intègre les audits de calibration et de sampling, le préenregistrement, la comparaison des représentations et la sélection avant scaling. Aucun résultat anticipé, aucun entraînement lancé, pause et holdout 2026 inchangés.

## 2026-12-26 — Vérifier la parité des scores et préserver deux transcriptions gelées

Date de séance, heures individuelles non disponibles. Résumés limités à ce dépôt, hors échanges privés, identifiants et sorties brutes.

- **Utilisateur** (résumé) — Vérifier l’existant, avancer dépôt par dépôt, tester la parité et documenter la reprise. Étendre ensuite la passe et fusionner les intégrations contrôlées.
- **Assistant** (résumé) — Dix tests historiques, trois intervalles, trois cas CRPS et ensemble, un cas Monte-Carlo et un rejet non fini. La CI historique échouait sur deux transcriptions invalides déjà remplacées par leurs v2. Les originaux conservent leurs chemins et leurs empreintes. Vérification stricte des deux échecs connus, compilation de tous les autres modules. [Protocole, limites et retour arrière](../PROJECT_TOOLKIT.md).

- **Assistant** (résumé) — Le contrôle local de l’arbre a bloqué quatre fichiers historiques inchangés. Les huit fichiers de maintenance ont été vérifiés séparément avec ce même contrôle.
- **Utilisateur** (verbatim) — « Oui, publier uniquement les fichiers vérifiés via GitHub »

## 27 décembre 2026 · Licence du projet

Résumé des échanges disponibles sur la licence de ce dépôt. Heures individuelles indisponibles. Les informations privées et les échanges hors sujet sont exclus.

- **Utilisateur** — Demande une licence très permissive pour partager ses créations et évoque MIT.
- **Assistant** — Compare MIT et 0BSD et précise la différence sur la conservation des mentions.
- **Utilisateur** — Retient MIT avec conservation du copyright et de la licence.
- **Assistant** — Ajoute la licence et précise dans le README la portée de l’autorisation et les droits des tiers.

## 27 décembre 2026 · Reprise avec les données disponibles

Jason demande de reprendre les tests innovants et de ne pas attendre les archives manquantes ni solliciter son intervention. Deux lots effectivement calculés, tous deux négatifs par rapport à la référence historique : [alphabet conditionnel, seize bras](../results/experiments/20261227_d1_context_alphabet/REPORT.md), [compensation après impulsion, quatre bras répliqués](../results/experiments/20261227_d1_impulse_reversal_replication/REPORT.md). Protocole, code et résultats agrégés archivés ; des témoins locaux appariés permettent d'avancer sans la banque gelée. Réserve 2022–2026 fermée, aucun 60 % confirmé.
