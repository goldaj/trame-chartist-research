# J+1 : le contraste de taille moyenne corrige deux jours, sans résultat robuste

| TRAIN → lot | Cas | TWIN | Taille moyenne | Nombre | Volume | Taille moyenne décalée |
|---|---:|---:|---:|---:|---:|---:|
| 2017–19 → 2020 | 366 | 56,696 % | 50,530 % | 56,282 % | 53,097 % | 56,549 % |
| 2017–19 → 2021 | 364 | 55,838 % | 51,637 % | 55,582 % | 52,564 % | 52,845 % |
| 2020 → 2021 | 364 | 55,838 % | 56,388 % | 53,628 % | 54,470 % | 53,214 % |

Les **deux bascules seulement** de la taille avec TRAIN court sont toutes les deux bonnes, mais la borne basse de l'écart vaut zéro et Brier est légèrement pire. Avec TRAIN long, les erreurs additionnelles sont plus nombreuses que les corrections (35/57 en 2020 puis 35/50 en 2021). La taille moyenne par heure n'identifie aucun gros ordre individuel et ne constitue pas un signal robuste ici. Pas de score confirmé, ni réserve. Rejouer `python check.py <archive Kraken XBT/USD H1 pré-2022> <sorties gelées TWIN>`, SHA inclus, 4 096 bootstraps mensuels seed 42.