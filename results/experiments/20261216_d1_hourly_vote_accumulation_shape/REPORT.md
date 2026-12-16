# D1 — Accumuler les avis horaires n’améliore pas la direction du jour suivant

| Bras | 2020 direction | 2021 direction |
|---|---:|---:|
| TWIN | **56,652 %** | **55,698 %** |
| Somme des marges horaires seulement | 52,064 % | 54,828 % |
| Somme et évolution entre les deux moitiés de journée | 53,249 % | 55,055 % |
| Évolution témoin, décalée de 8 h | 52,215 % | 52,286 % |
| Votes horaires binaires, même découpage | 53,894 % | 55,014 % |

Le changement de forme préserve l’avantage face à la rotation sur les deux lots, mais **ne bat ni TWIN ni le témoin binaire de façon répétée**. Il répare/dégrade **25/39** décisions puis **22/24** par rapport à TWIN. Brier 0,244176 / 0,252829 contre 0,243257 / 0,249911. L’ordre change le token sur 223 origines chaque année. Deux jours 2020 repli TWIN faute des 24 heures exactes ; 365/365 actifs en 2021.

L’instant de coupure a été vérifié avec les 24 clôtures H1 strictement avant l’origine J+1. Aucun résidu horaire ni vérité future n’entre dans ces tokens ; l’apprentissage des résidus quotidiens reste après clôture. L’usage de la confiance H1 dans un arbitre et dans un token quotidien sont deux tests différents ; aucun gain robuste ici. Réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
