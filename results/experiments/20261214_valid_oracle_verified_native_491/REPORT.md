# VALID — sélection idéale, libre à chaque prévision : 91,31 % H+1 et 97,82 % J+1

**Ces plafonds utilisent la réponse après coup.** Ce ne sont pas des taux de prévision. Sur [491 branches aux seuils tracés](../20261214_valid_oracle_static_threshold_wiring/REPORT.md), sans intervalle minimal entre deux changements :

| Même historique | H+1 (43 800 origines) | J+1 (1 826 origines) |
|---|---:|---:|
| CUT / TWIN | 55,714 % | 54,521 % |
| Vote majoritaire avec seuil d’origine | 55,716 % | 53,783 % |
| Oracle par origine, seuil uniforme | 92,594 % | 97,381 % |
| **Oracle par origine, seuil d’origine** | **91,305 %** | **97,822 %** |
| Témoin oracle, médiane des permutations stratifiées | 90,692 % | 97,407 % |

Le changement de seuil affecte 85 614 votes H+1 (3 branches) et 577 votes J+1 (2 branches) ; ce ne sont pas des dates distinctes. En revanche, **aucun vote au seuil d’origine n’est différent hors activation** lorsqu’on impose le repli explicite CUT/TWIN : les oracles brut et avec repli coïncident ici. Quatre doublons H et trois D retirés ; restent 254 et 232 votes avec la référence, sans constantes ni compléments exacts. L’oracle corrige 15 669 erreurs H+1 et 796 J+1 ; 3 727 et 40 erreurs sont communes à toutes les branches.

**Ce que ça tranche.** Le réservoir de directions différentes suffit avec un arbitre qui connaît déjà la réponse, mais un mélange sans information de sélection ne bat pas vraiment la référence. Un simple témoin préservant la diversité calendaire donne déjà une grande part du plafond. Et l’écart vaut un diagnostic, pas un test de significativité : les 64 permutations déplacent conjointement le masque de désaccord par année UTC, heure ou jour de semaine, et sens de la référence. Les lots 2017–21 sont exploratoires. L’origine de bord en 2016, dont il manque une classe, ne reçoit pas de précision annuelle.

**Étape suivante.** Figer avant toute évaluation une sélection de branches dont les variables à l’origine et les délais sont vérifiés. À chaque heure/jour, autoriser le routeur à garder CUT/TWIN ou changer de branche, mais mesurer sur des prédictions construites seulement avec les informations connues alors, y compris pour le retour d’expérience sur les erreurs. Comparer à un vote simple et un rapport égal d’activations. Aucune réserve 2022–26, aucun ajustement dans ce cycle.

Rejeu : `python verified_native_oracle.py RACINE REGISTRE.json COUVERTURE.json MANUEL.json STATIQUE.json`. Le script n’exporte que les [agrégats](metrics.json), épingle le registre et contrôle l’intégrité avant comparaison. Les fichiers d’admission sont issus des audits de schéma et de code.
