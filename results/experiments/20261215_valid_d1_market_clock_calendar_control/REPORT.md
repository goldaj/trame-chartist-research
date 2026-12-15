# VALID · Les exceptions du calendrier ne changent directement que trois décisions

Même essai J+1 actions/GLD, **1 095** origines 2019–21 et **697** dates d'apprentissage. Le calendrier lundi–vendredi remplace l'âge de marché ; l’hybride garde son coefficient et réinjecte la vraie ancienneté sur les seules dates discordantes.

| Bras | Précision équilibrée | Réparées / dégradées | Oracle avec TWIN |
|---|---:|---:|---:|
| TWIN | 55,062 % | — | — |
| Vrai âge, ajusté sur vrai âge | 56,117 % | 44 / 33 | 59,139 % |
| Calendrier lundi–vendredi seul | 54,819 % | 19 / 22 | 56,838 % |
| Calendrier ajusté sur la semaine, âge réel à l’inférence | 54,930 % | 21 / 23 | 57,034 % |

À coefficient fixé, remplacer l'âge sur 41 origines ne change que **3 directions**. Toutes les probabilités des 1 054 autres cas restent exactement identiques, ce que contrôle le script. Le score supérieur de la vraie horloge vient donc surtout d'un coefficient **appris différemment** qui change aussi les jours ordinaires, pas de trois bonnes alertes nouvellement exploitables sur jours exceptionnels. Le gain de 56,117 % sur 55,062 % reste incertain (IC95 [−0,738 ; +2,777] points) et même l’oracle à deux bras reste sous 60 %. Ni sortie individuelle ni réserve utilisée.
