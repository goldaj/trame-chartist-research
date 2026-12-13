# D1 — Le gain de l'arbitre ne survit pas au transfert face à l’additif

Même famille mensuelle et même seuil pour les quatre bras, **1 826 jours 2017–21**. Les deux portes sont celles apprises sur les 651 jours anciens et reproduisent leurs 46 interventions chacune sur 2015–16 avant transport. Aucun seuil annuel n'a été utilisé pour le score.

| Bras | Précision équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| Additif mensuel seul | **54,215 %** | 0,247272 | 0 / 0 |
| Amplitude passée | 53,994 % | 0,247273 | 22 / 30 |
| Confiance | 53,723 % | 0,247311 | 20 / 33 |
| Mot de trois signes en permanence | 51,778 % | 0,248576 | 341 / 364 |

Amplitude−confiance **+0,271 point**, IC mensuel apparié [−0,620 ; +1,160]. Amplitude−additif **−0,221 point**, IC [−0,956 ; +0,547]. Toutes les bascules des portes vont de hausse vers non-hausse, à quotas causaux identiques mais à nombres d'interventions réalisés différents (52 et 53 sur 705 désaccords). Ne pas retoucher les portes après ce test : le petit gain ancien face au repère n'est pas reproduit et aucune supériorité sur la confiance n'est démontrée. Chercher des familles dont les corrections couvrent les deux classes plutôt que raffiner ces deux portes. Pas de comparaison modifiée avec TWIN.

[Protocole](PROTOCOL.md) · Code et mêmes entrées que le [test d'horloge](../20261213_d1_router_frozen_transport/REPORT.md). Garde UTC et deux sorties identiques. Aucun prix, prévision individuelle ni réserve.