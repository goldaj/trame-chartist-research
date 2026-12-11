# VALID — Preuve de redondance des contraintes de synchronisation

Exploration exhaustive reproduite : 22 états avant double synchronisation (deux ensembles et âge saturé), toutes transitions binaires examinées, aucun état terminal interdit. La première double synchronisation a toujours un délai d’au moins deux pas et des états distincts, à toute longueur. Les deux conditions sont donc strictement redondantes pour cette paire d’automates.

La variante délai ≥3 conserve 1 186 des 1 476 mots synchronisés de longueur 12. `000000100101` et `000000101001` ferment tous deux à 12, avec trois symboles 1. Le premier a un délai 2, le second 3 : le délai élargi n’est pas un simple compteur ou une durée totale. Viable pour un pilote seulement ; pas une preuve de prévision.
