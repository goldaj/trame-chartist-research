# D1 — Hausse de l'ON RRP : cinq corrections en 2021, aucune occasion en 2020

| Route J+1 | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN local | 56,652 % | **55,698 %** |
| Vote de trois experts | **62,675 %** | 52,073 % |
| Hausse du total RRP autorise le dissident baissier | **62,675 %** | 53,477 % |
| Même hausse calculée cinq opérations plus tôt | **62,675 %** | 52,367 % |
| Disponibilité seule, sans regarder le montant | 60,754 % | 52,743 % |

En 2021, le filtre exact retourne la décision du vote sur **cinq jours, cinq opérations distinctes, cinq corrections et aucune nouvelle erreur**, sans rattraper TWIN. En 2020, le montant ne déclenche **aucune** bascule : son 62,675 % reproduit le vote gelé qui avait déjà été communiqué. Le témoin retardé donne 2 corrections et 1 nouvelle erreur en 2021; la simple disponibilité, 10 et 8. Le support utilisable par le filtre était de 27 et 18 désaccords baissiers avant le filtre du montant. Le résultat motive un témoin apparié sur le placement des cinq corrections, pas un score confirmé.

Le CSV FRED a expiré; l'archive primaire NY Fed pré-2022 a donné **751 observations uniques** à 13:15 ET et les **quatre montants repères** de juin correspondent au FRED. Utiliser uniquement le total, pas la ventilation par type. Le code retarde chaque opération au lendemain UTC et exclut le passage de mois ou du changement de taux signé. `lastUpdated` n'est pas traité comme preuve d'un premier reçu. Date de l’opération, heure de clôture et édition du résultat doivent rester distinctes. Réserve fermée, marqueur UTC passé. Rejouer avec `PYTHONPATH=. python check.py frozen_pressure.py . frozen_parent.py frozen_loader.py`, archive épinglée et conditions dans [l’amendement](SOURCE_AMENDMENT.md) et [la garde](SOURCE_CLOSE_GUARD.md). [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
