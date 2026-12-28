# Identité et alphabet légal de l'horloge de records alternés

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/7787b0dc1ab9fead35d717b55f54113baf4a089d/research/glass_ceiling/20261228_record_alternation_first_closure_identity/PROTOCOL.md). 6 162 243 mots de longueur 8 sur quatre alphabets, 7 042 721 assertions exactes ; synthétique uniquement, aucune donnée marché, ni simulation prédictive.

## Identités

À l'arrêt déclenché par le deuxième changement de côté, on vient d'établir un record strict sur le côté initial : le minimum et le maximum comprennent zéro dès l'ouverture du mot. Donc le dernier côté et le signe du cumul sont identiques et correspondent au premier côté. Au cap sans déclencheur, dernier côté nul implique que le cumul a toujours été nul ; sinon le signe du cumul peut être −,0,+. Par conséquent pour longueur 3–7 (arrêt uniquement par déclenchement), deux états `(signe, dernier côté)=(+,+),(-,-)` sont possibles ; pour longueur 8 au plus sept états (six couples dernier côté ± et signe quelconque, plus (0,0)). **L'alphabet réellement accessible est au plus 17 états sur 54 nominaux** pour (longueur, signe, côté), tous réalisés avec les sept niveaux entiers testés. Pour la marche unitaire, premier record nécessite ≥1 pas, premier record opposé ≥2 autres, puis record strict sur le côté initial ≥3 autres. Donc aucune clôture déclenchée avant 6 pas ; l'alphabet légal du cas ternaire est de 11 états, déjà tous réalisés à huit pas. Ce diagnostic porte sur l'émission, non sur la prédiction, et le côté peut être redondant lors d'un déclenchement sans l'être au cap.

| Alphabet | Mots | Déclenchements réels / signes | Durée réelle plus courte | Durée signes plus courte | États |
|---|---:|---:|---:|---:|---:|
| 2 | 256 | 16 / 16 | 0 | 0 | 8 |
| 3 | 6561 | 104 / 104 | 0 | 0 | 11 |
| 5 | 390625 | 29196 / 11776 | 18940 | 2200 | 15 |
| 7 | 5764801 | 623482 / 215784 | 451346 | 47138 | 17 |

Les signes seuls ne donnent pas une relation d'ordre universelle des frontières. À cinq niveaux, [-1,2,-2,-2,-2,-2,-2,-2] ferme réellement plus tôt, [-2,1,1,-2,-2,-2,-2,-2] ferme plus tôt en signes. Même pour ces alphabets uniformes de mots, ne pas convertir en fréquence de marché. À sept niveaux, 473 548 mots déclenchent seulement en valeur réelle, 65 850 uniquement en signe ; le découpage quantifié peut éliminer ou créer un événement. En H1/D1 les variantes UNIT-CLOCK mesurent donc une modification de frontière, pas un simple changement de contenu. [Mesures](metrics.json). Aucune nouvelle évaluation de marché ni gain établi.
