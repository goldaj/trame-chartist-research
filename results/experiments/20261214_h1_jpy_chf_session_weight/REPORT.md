# H+1 · Pondérer les séances ne change rien au croisement yen/franc
Protocole préalable 564d9fa07686fecb68871457fb36ce7e2d33f0fa. 9 936 heures TRAIN issues de **414 séances**, soit exactement 24 heures par séance. Donc donner un poids identique à chaque heure ou à chaque séance produit **strictement les mêmes poids d'entraînement** et les mêmes modèles pour les deux horloges. Ce constat est distinct de l’indépendance statistique : on ne gagne pas 24 publications par jour. MONITOR : 17 987 heures éligibles sur **750 séances**, 26 279 heures avec repli CUT.

| BA panel complet | Premier minuit Ottawa | Retard d'une séance |
|---|---:|---:|
| CUT d’origine | 55,964 % | 55,964 % |
| Âge + USD/CAD | 55,783 % | 55,952 % |
| + mode commun et croisement | 55,833 % | 55,811 % |
| Mêmes champs, poids par séance | 55,833 % | 55,811 % |

Le bras complet fait 464 réparations/499 dégradations puis 176/217 avec retard. Delta par blocs du bras pondéré vs CUT [−0,342 ; +0,061] pp avec la première horloge, [−0,283 ; −0,027] pp avec retard. Ni preuve de gain ni preuve d’heure de disponibilité historique. La répétition du même facteur dans le token doit être prise en compte dans l'incertitude d'évaluation ; changer seulement le poids par séance alors que toutes les séances ont même taille ne peut rien corriger. Aucune réserve ni valeur unitaire publiée.
