# VALID · Le petit gain minute à J+1 ne se réplique pas hors de l’apprentissage 2020

Même définition du premier bord, même seuil et même traitement UTC que le pilote. Pour son rejeu, la première journée d'apprentissage doit être entièrement dans 2020 ; sinon ajouter les données 2019 change artificiellement le train de référence à la frontière. Le contrôle exact du pilote est passé après vérification de cette condition, sans sélectionner de résultat.

| Train → test | Train / test | TWIN | Premier bord M1 | Corrections / dégradations | Oracle TWIN + premier bord |
|---|---:|---:|---:|---:|---:|
| 2019 → 2020 | 343 / 365 | 56,832 % | 55,559 % | 10 / 15 | 59,640 % |
| 2020 → 2021 | 343 / 364 | 55,838 % | 56,400 % | 6 / 4 | 57,500 % |
| 2019–20 → 2021 | 708 / 364 | 55,838 % | 53,138 % | 4 / 14 | 56,950 % |

Le petit gain 2021 repose sur sept mois informatifs (retournement mensuel hypothétique bilatéral 0,53125). L’ajout de l’historique 2019 détériore le même test et la réplication en 2020 perd également. En plus, un **oracle** utilisant le témoin volontairement désordonné des demi-journées atteint 65,344 % sur 2020 : ses 30 réparations viennent avec 31 dégradations et son score utilisable reste **56,770 %**, sous TWIN. La marge théorique peut donc refléter un fort renouvellement des erreurs sans pouvoir décider lesquelles corriger. Aucune conclusion de rentabilité, aucun accès à la réserve ni export de prédictions individuelles. Les valeurs d'oracle ne sont pas des gains validés.
