# D1 · La boucle libre ETH/USD ne se transfère pas au BTC/USD

Sur les mêmes **1 826** cibles BTC Bitstamp, vérifier toutes les clôtures et retrouver exactement les labels TWIN. Mot appris à partir de huit variations quotidiennes closes, mêmes seuils et amortissement résiduel ; zéro ne remplace jamais une clôture manquante. Mot non nul sur 1 362 jours ajustables en libre, 312 en strict et 1 363 après rotation.

| Bras | Précision équilibrée | Réparées / dégradées |
|---|---:|---:|
| TWIN | 54,521 % | 0 / 0 |
| Rendements seuls | 54,673 % | 6 / 3 |
| Boucle libre | 53,198 % | 86 / 110 |
| Boucle stricte | 54,088 % | 45 / 52 |
| Boucle libre, lettres tournées | 54,216 % | 27 / 32 |

Le signe de boucle libre dégrade les rendements seuls de **1,475 point**, IC95 mois [−2,874 ; −0,095]. Il dégrade TWIN de 1,322 point, IC [−2,823 ; +0,063]. Brier légèrement meilleur que TWIN (0,247680 contre 0,247736), mais le témoin tourné fait encore mieux (0,247623), sans avantage directionnel. La différence ne remet pas en cause les cinq corrections ETH/USD 2021 dans leur propre lot ; elle montre qu’on ne peut pas les transférer mécaniquement. Modèle BTC résiduel et fit chronologique annuels différents de la tête ETH : ne pas attribuer toute la différence au seul actif.

Rejouer au sein du corpus `PYTHONPATH=. python check.py`, un fil CPU. Contrôle UTC, étiquettes, mutation future et lacune exécutés. Empreintes et agrégats seuls publiés, réserve fermée.
