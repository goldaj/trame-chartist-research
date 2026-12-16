# VALID — Le vote de trois experts dépasse 60 % en 2020 seulement

Règle prédictive figée avant le rejeu : chaque origine sur support commun donne une voix à TWIN, une à la pression de prix et une à la précédence volume/amplitude. Hors support, TWIN. Aucun accès aux réponses à l’origine du vote.

| Direction équilibrée sur toutes les origines | 2020 (366) | 2021 (365) |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Précédence seule sur même support | 61,082 % | 51,311 % |
| Vote avec précédence | **62,675 %** | 52,073 % |
| Vote avec précédence tournée de 8 h | 58,350 % | 53,183 % |
| Oracle à deux (réponses connues après coup) | 69,456 % | 59,214 % |
| Oracle à trois, vraie précédence | 71,134 % | 64,176 % |
| Oracle à trois, rotation témoin | 70,252 % | 61,675 % |

Le vrai vote répare/dégrade **34/14** décisions en 2020 et **5/18** en 2021. Écart contre TWIN : +6,024 points en 2020 (intervalle par mois [2,169 ; 10,471]), puis −3,625 en 2021 ([−6,736 ; −1,065]). Le franchissement 2020 est réel pour cette règle sur ce lot exploratoire déjà observé, **pas répliqué et pas une confirmation du seuil**.

L’ajout de la précédence ajoute **6 puis 18** réparations uniques à l’oracle ; la rotation en ajoute **3 puis 9**. Ce potentiel supplémentaire existe même quand le modèle perd seul, mais la majorité ne sait pas le capter. Le support commun compte 309 et 307 origines, fixé avant analyse par les quatre séries de l'essai parent. La précédence et la rotation reproduisent au bit du score l'essai non restreint. Réserve 2022–26 fermée ; contrôle UTC passé. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json) · [Essai D1](../20261216_d1_volume_range_precedence/REPORT.md).
