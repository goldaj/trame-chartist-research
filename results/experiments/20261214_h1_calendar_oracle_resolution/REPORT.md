# H+1 CUT — Un calendrier détaillé suffit à gonfler le plafond

43 800 origines historiques gelées, référence **55.714 %** inchangée. À chaque cellule l'oracle choisit, après avoir vu toutes les cibles, d'inverser ou non toutes les prévisions. Aucun entraînement, aucune décision anticipée, aucune cible réservée utilisée.

| Calendrier | Cellules | Origines médianes par cellule | Oracle | Témoin décalé, médiane / max |
|---|---:|---:|---:|---:|
| Base | 168 | 261 | 55.825 % | Identique par construction |
| + mois | 2016 | 22 | 59.795 % | 59.802 % / 59.944 % |
| + rang de semaine | 9936 | 5 | 69.932 % | 70.002 % / 70.170 % |

L'oracle détaillé fait 69,932 %, moins que la médiane des calendriers tournés (70,002 %). Le passage vers 70 % ne prouve pas l'existence d'un arbitre causal. Les témoins échangent le gain pondéré à l'intérieur de chaque bloc année × calendrier grossier, en préservant exactement la référence et les tailles de cellules. Avant d'entraîner un routeur par grammaire, contrôler un vocabulaire sans contenu de taille comparable, puis un repli vers son parent.

Origine = clôture cible moins une heure. Les deux bornes figurent dans les métriques ; la première origine précède de 1 h la première clôture cible en 2017. Cohorte et SHA sont épinglés dans le code. `OPENBLAS_NUM_THREADS=1 python run.py H1 CHEMIN_PRÉVISIONS_GELÉES` ; le fichier prédictif n'est pas publié ici.
