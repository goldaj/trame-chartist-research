# J+1 TWIN — Un calendrier détaillé suffit à gonfler le plafond

1 826 origines historiques gelées, référence **54.521 %** inchangée. À chaque cellule l'oracle choisit, après avoir vu toutes les cibles, d'inverser ou non toutes les prévisions. Aucun entraînement, aucune décision anticipée, aucune cible réservée utilisée.

| Calendrier | Cellules | Origines médianes par cellule | Oracle | Témoin décalé, médiane / max |
|---|---:|---:|---:|---:|
| Base | 7 | 261 | 54.521 % | Identique par construction |
| + mois | 84 | 22 | 57.929 % | 58.326 % / 58.657 % |
| + rang de semaine | 414 | 5 | 69.879 % | 69.260 % / 69.870 % |

L'oracle détaillé fait 69,879 %, à 0,008 point du meilleur des 31 décalages et au-dessus de leur médiane. Ce n'est pas un test de significativité : ces décalages sont déterministes, ne sont pas indépendants et ne suffisent pas à exclure les effets de tendance ou de saison. Le passage vers 70 % ne prouve pas l'existence d'un arbitre causal. Les témoins échangent le gain pondéré à l'intérieur de chaque bloc année × calendrier grossier, en préservant exactement la référence et les tailles de cellules. Avant d'entraîner un routeur par grammaire, contrôler un vocabulaire sans contenu de taille comparable, puis un repli vers son parent.

Origine = clôture cible moins 24 h. Les deux bornes figurent dans les métriques ; la première origine précède de 1 j la première clôture cible en 2017. Précontrôle UTC local : trois jours tests acceptés, y compris les transitions DST, et trous rejetés. Cohorte et SHA sont épinglés dans le code. `OPENBLAS_NUM_THREADS=1 python run.py D1 CHEMIN_PRÉVISIONS_GELÉES` ; le fichier prédictif n'est pas publié ici.
