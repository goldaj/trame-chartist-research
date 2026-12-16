# GRAM · Le type d’absence compte quand les pannes de collecte deviennent plus fréquentes

Le simulateur sépare un silence d’origine informatif et une panne de collecte indépendante. La cause est connue par diagnostic à l’origine du test, pas déduite des réponses futures.

| Brier sur toutes les origines ↓ | Collecteur stationnaire | Pannes de collecte de 10 % à 60 % |
|---|---:|---:|
| Fréquence globale, réapprise | 0,25051 | 0,25051 |
| Absence fusionnée, figé | 0,24373 | 0,25483 |
| Absence fusionnée, réappris | 0,24296 | 0,25035 |
| Cause conservée, réappris | **0,24199** | **0,24756** |
| Étiquettes de cause permutées à l’inférence | 0,24468 | 0,25250 |
| Modèle d’observation connu | 0,24045 | 0,24581 |

En cas de changement, le modèle à causes distinctes fait **53,79 %** contre **53,45 %** pour le masque fusionné réappris. Sur les seules absences, sa Brier passe de **0,25171 à 0,24794** face au témoin fusionné. Permuter silence et panne tout en préservant le masque binaire et le volume par cause efface le gain. Le type n’améliore pas les décisions partout : en scénario stationnaire, la précision est pratiquement la même (58,66 % vs 58,72 %), malgré de meilleures probabilités. Les 192 mutations de suffixe passent.

Application limitée pour TRAME : un diagnostic de disponibilité ne mérite son propre état que s’il était réellement connu à l’origine. **Une requête DVOL refusée aujourd’hui ne raconte rien sur l’état du marché en 2021** ; elle délimite la couverture du jeu d’étude. S’il manque l’information d’origine, garder « cause inconnue », sans inventer ni une interruption du marché ni un point neutre. Ce test n’utilise aucun cours et ne valide aucune performance de marché.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Chiffres](results.json).
