# Un total national stable ne distingue pas un choc régional

Sur **3 125 configurations artificielles de cinq régions**, on appelle événement un total d’amplitude au moins 4 ou une composante d’amplitude au moins 4. **970** configurations déclenchent un événement malgré un total sous le seuil ; dont **330** avec un total exactement nul. Comptage de configurations possibles, pas estimation de fréquence ni reproduction de la politique EIA.

| Signature | Alphabet réalisé | Bits fixes minimaux | Configurations où le code seul ne tranche pas l’événement |
|---|---:|---:|---:|
| Net | 21 | 5 | 1 111 |
| Net + somme des modules | 61 | 6 | 510 |
| Net + plus grand module régional | 33 | 6 | 0 |
| Net + masque signé des régions au-dessus du seuil | 1 053 | 11 | 0 |

À budget identique de 6 bits sur cette grille, **le maximum régional** fait mieux que la somme des modules pour repérer l’existence d'un événement. Il ne rend pas les régions ou les signes déductibles pour autant : 19 classes de code restent ambiguës pour le masque. Si le besoin est juste une alerte, un bit « événement calculé » suffit ; si la grammaire apprend une différence régionale, garder le masque signé ou des champs distincts, sans prétendre reconstruire les cinq amplitudes exactes.

Les cas miroirs et les annulations sont testés. Pour la [source EIA](../20261215_world_eia_gas_storage_first_vintages/REPORT.md), ceci recommande un témoin national séparé, puis une qualification des premières valeurs régionales ; aucun score marché ni accès à la réserve. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `node check.mjs`.
