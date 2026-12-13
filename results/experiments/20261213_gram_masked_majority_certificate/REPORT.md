# GRAM — Un cycle peut être certifié malgré un canal absent

Sur **4 368 multiensembles synthétiques de cinq séances**, supprimer les absences paire par paire annonce 180 cycles, dont **162 ne sont pas garantis** par toutes les complétions. Une borne stricte sur chaque comparaison certifie **les mêmes 18 cycles** que l'énumération exacte, dont **six avec au moins une séance incomplète**. Exiger systématiquement cinq séances complètes perd ces six cas. Sur trois séances, aucune des 308 configurations masquées ne permet de certifier un cycle.

| Nombre de séances | Cas | Cycles certains | Dont cas masqués | Cycles impossibles | Cas ambigus |
|---|---:|---:|---:|---:|---:|
| 3 | 364 | 2 | 0 | 252 | 110 |
| 5 | 4 368 | 18 | 6 | 2 412 | 1 938 |

Attention à l'autre sens : borner chaque arête séparément **surestime la possibilité** d'un cycle dans 102 cas sur trois séances et 876 sur cinq. Exemple : deux rangs complets ABC et BCA, troisième séance où seul B>C est connu. Les majorités A>B et C>A peuvent chacune exister séparément, mais les satisfaire ensemble imposerait un ordre impossible dans cette troisième séance. À retenir : un certificat marginal d’orientation est sûr ; pour affirmer qu’un cycle est possible, respecter la transitivité de chaque classement ou renvoyer « indéterminé ».

Ces cas ne sont pas des taux de marché et ne constituent pas une nouvelle preuve prédictive. Les séances ne sont pas pondérées ici ; la règle nécessite toujours une horloge d'observation causale. [Protocole](PROTOCOL.md) · [Code](fixture.js), `node fixture.js`.
