# VALID — La porte J+1 n’ouvre pas le sens le plus utile

Sur les 1 826 jours du [pilote mensuel](../20261213_d1_router_monthly_only/REPORT.md), la référence mensuelle est à 54,215 %. Cette vérification utilise les étiquettes après coup pour mesurer un plafond, **pas pour prédire**.

| Sens du changement | Désaccords | Erreurs corrigeables sans quota | Corrections parfaites sous quota de préfixe | Plafond dans ce seul sens |
|---|---:|---:|---:|---:|
| Hausse → non-hausse, seul sens des deux portes | 214 | 90 | 53 | **57,359 %** |
| Non-hausse → hausse, jamais essayé par ces portes | 491 | 251 | 122 | **60,421 %** |

Plafond sous quota avec les deux sens : **63,564 %** ; sans quota : 72,320 %. Le seul sens de la variante testée ne peut donc pas atteindre 60 % sous ce quota, même en réparant parfaitement. Avec 53 corrections parfaites dans ce sens, il faudrait encore au minimum **52 corrections sans dégradation** dans l’autre. Ce passage théorique n'est pas une preuve d'un état observable qui sélectionne ces jours : cette famille n'a pas battu le repère.

[Protocole](PROTOCOL.md) · garde UTC, récurrence indépendante confirmant le nombre maximal à chaque préfixe, aucune modification du seuil ni de TWIN. Aucun prix, prévision par jour ni période réservée.