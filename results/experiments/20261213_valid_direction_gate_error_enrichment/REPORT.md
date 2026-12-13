# VALID · L’erreur précédente sélectionne moins bien qu’un témoin à même budget

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)

| Comparaison, retournements uniquement dans les désaccords | H+1 (43 796 h) | J+1 (1 824 j) |
|---|---:|---:|
| Occasions de choisir entre repère et dernier signe | 34 210 | 1 095 |
| Cas sélectionnés après erreur précédente | 17 413 | 653 |
| Réparations réelles / attendues à compte apparié | **7 336 / 7 584,98** | **280 / 290,51** |
| Δ BA réel / attendu vs repère | **−6,280 / −5,142 pts** | **−5,474 / −4,315 pts** |
| Écart net au témoin à compte apparié | **−1,138 pt** | **−1,159 pt** |
| Plafond si ces mêmes cas ne font que réparer leurs erreurs | 72,457 % | 69,768 % |

Le témoin garde le nombre de retournements par trimestre, sens du repère et classe de marge ; ses valeurs sont des espérances exactes, pas des essais indépendants ni des intervalles statistiques. 120/120 strates échangeables à H+1, 103/119 à J+1 (571/653 sélections dans ces strates non triviales). Le déficit demeure même sur ce témoin qui sait à quel point le modèle hésitait. La couverture serait suffisante si on pouvait voir quels cas seront des erreurs ; **l’information « je me suis trompé au pas précédent » ne les enrichit pas** dans cette formulation. Ne pas requalifier le plafond en score, ni inverser après coup la règle ; un autre candidat doit gagner à budget et marge appariés, dans des périodes non utilisées pour le choisir.

Rejeu : `python run.py H1 ARCHIVE_CUT` ou `D1 ARCHIVE_TWIN`. Deux sorties identiques, réplique des scores des deux pilotes, fenêtres natives contiguës, aucun fit ni accès à la réserve.
