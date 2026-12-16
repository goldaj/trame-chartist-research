# GRAM · Mélanger deux grammaires amortit les erreurs, sauf si le vrai régime est hors du menu

96 suites de 512 transitions par générateur fictif. Chaque modèle prédit le prochain token, le note, puis apprend de la réponse. Le mélange et la bascule dure font les **mêmes choix binaires** ; leurs probabilités ne sont pas les mêmes.

| Brier, plus bas = mieux | Bascule dure | Mélange | Compteur 5 | Compteur 32 | Probabilité 0,5 |
|---|---:|---:|---:|---:|---:|
| Alternance de régimes tous les 8 pas | 0,28187 | **0,24612** | 0,26128 | 0,25521 | 0,25000 |
| Tous les 32 pas | 0,20717 | **0,19742** | 0,20292 | 0,28329 | 0,25000 |
| Sans régime, iid à 0,5 | 0,33974 | 0,27898 | 0,27586 | 0,25764 | **0,25000** |
| Stationnaire à 0,6, non proposé par les deux grammaires | 0,31769 | 0,26598 | 0,26596 | **0,24693** | 0,25000 |

L’exactitude du mélange vaut 59,66 % et 72,11 % dans les deux générateurs qui emploient ses régimes, contre environ 80 % pour le plafond qui connaît le régime. Dans **les trois premières émissions après une bascule**, elle chute à **39,29 % et 39,53 %** ; le modèle ne sait pas anticiper le changement, même quand les deux règles sont correctes. Dans le témoin stationnaire, le compteur à 32 pas fait **57,40 %** contre **53,69 %** au mélange. Et dans le bruit, le mélange s’aventure loin de 0,5 sans gagner en exactitude.

Le premier enseignement testable est de garder un expert simple (stationnaire, partiellement réappris ou neutre) dans le menu, plutôt que forcer une bascule entre deux règles spécialisées. Savoir quand le choisir reste à tester. Les 384 mutations du suffixe laissent inchangées les prévisions jusqu’à l’émission concernée. Aucune donnée ni performance BTC.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Brier, exactitude et log-loss](results.json).
