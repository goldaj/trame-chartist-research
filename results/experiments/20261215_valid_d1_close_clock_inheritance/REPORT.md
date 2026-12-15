# VALID · Quatre expériences héritaient d'une fenêtre décalée d'une heure

Les quatre rejouent les mêmes 1 826 dates (1 706 ajustements), avec TWIN inchangé à **54,521 %**. Les données originales étaient bien déjà connues à l'origine. En revanche la fenêtre H−24 à H−1 inclut la dernière bougie du jour précédent et omet celle qui clôt exactement le jour étudié. Comparaison non optimisée sur la fenêtre H−23 à H.

| Famille | Meilleur bras autre que TWIN, fenêtre décalée | Meilleur bras autre que TWIN, journée exacte |
|---|---:|---:|
| Ordre des extrema | 54,410 % | 54,410 % |
| Mèches multi-échelle | 54,597 % | 54,817 % |
| Révision d'ancre | 54,410 % | 54,461 % |
| Alignement volume-prix | 54,495 % | 54,360 % |

Les maxima sont descriptifs et peuvent porter sur des variantes différentes. Le découpage H4 centré au milieu du jour fait 53,410 → 54,817 %, soit **+0,296 point contre TWIN** après correction, IC95 [−0,809 ; +1,341], 71 réparations / 65 dégradations ; Brier légèrement moins bon. Pas de gagneur robuste. Le nombre de mots changés dans le test d'ancre passe de 188 à 167. Les quatre sources Python sont archivées sous `replay/` pour réplication, sans données, aucune modification des essais historiques. Contrôle UTC passé, réserve fermée.
