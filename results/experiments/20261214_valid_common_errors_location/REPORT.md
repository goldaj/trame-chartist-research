# VALID : les erreurs communes du menu ont deux rôles différents selon l’horizon

Sur 26 279 heures / 1 095 jours de MONITOR, même menu de 235/209 voix (dédupliqué en TRAIN). Le repère n'est jamais seul faute d’activation : au moins un expert est actif sur chaque date. En revanche, tous les experts peuvent voter dans le même sens que lui.

| Diagnostic rétrospectif | H+1 | J+1 |
|---|---:|---:|
| Repère | 55,964 % | 55,062 % |
| Dates d'accord unanime | 5 804 | 65 |
| Erreurs en accord unanime, hors portée du menu | **2 359** | **25** |
| Dont marge du repère haute (seuil médian TRAIN) | 1 736 (73,59 %) | 25 (100 %) |
| Dont direction vraie à la baisse | 2 044 (86,65 %) | 14 (56,00 %) |
| Erreurs du repère avec un vote dissident | 9 212 | 469 |
| Plafond si une nouvelle famille corrigeait **uniquement** tous les cas communs | **65,093 %** | **57,376 %** |
| Plafond des experts existants, choix libre connaissant chaque réponse | 90,872 % | 97,686 % |

La confiance haute apparaît souvent dans les erreurs communes mais **ne les désigne pas** : en H+1 l’erreur pondérée dans le groupe unanime est même plus faible à marge haute (40,24 %) qu’à marge basse (45,25 %). Contredire indistinctement l'unanimité ferait plus de dommages que de réparations. Le déséquilibre vers les vraies baisses à H+1 est descriptif, connu après coup, jamais une variable de sélection.

**Priorisation.** Une famille réellement distincte visant l’extérieur du menu peut augmenter beaucoup l’enveloppe horaire. À J+1, se limiter à cet extérieur ne peut pas suffire pour 60 %, même parfaitement : il faut encore apprendre quelles corrections activer **dans** les désaccords. Toutes les masses sont calculées sur le même dénominateur équilibré ; ces plafonds ne sont pas des scores.

Rejeu `python replay.py RACINE REGISTRE.json CARTE_NATIFS.json` avec la [reconstruction de carte précédente](../20261214_valid_full_menu_sparse_router/REPORT.md). Agrégats uniquement. Aucun ajustement, aucune réserve ouverte.
