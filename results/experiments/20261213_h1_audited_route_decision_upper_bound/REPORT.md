# H1 · 40 746 fermetures comptées, au plus 966 décisions ouvertes

Les trois politiques figées examinées dans [l’audit](../../../research/plateau_audit/reading/0290.md) totalisent 40 746 fermetures en les additionnant, mais ne diffèrent de CUT que sur **326 + 327 + 313** décisions au plus. Les trois métriques publiées utilisent la même référence gelée et indiquent les changements dans `pooled.scores.cross.changed_vs_reference`. La comparaison porte sur les mêmes 43 800 origines.

| Politique figée | Fermetures | Changements | Plafond sans aucune casse |
|---|---:|---:|---:|
| Retours et parités | 1 771 | 326 | 56,480 % |
| Inversion résiduelle en pile | 23 326 | 327 | 56,482 % |
| Croisement strict | 15 649 | 313 | 56,449 % |
| Union la plus favorable | chevauchement inconnu | ≤966 | **57,983 %** |

Avec 21 289 cas de la classe minoritaire, la meilleure correction possible vaut 1/(2×21 289) en précision équilibrée. Partant de **55,7143 %**, il faut au moins **1 825** corrections parfaites pour atteindre 60 %. Même avec zéro recouvrement, toutes réparables et toutes dans la classe qui pèse le plus, il manquerait **859** décisions. Ce n’est ni un score ni une borne sur des modèles réentraînés ou d'autres règles. L’empreinte publique archivée de la référence concorde entre les trois métriques ; les comptes de classes et le repère ont été vérifiés dans la copie locale CUT, sans publier de cas. [Protocole](PROTOCOL.md) · [Calcul exact](bound.py) · [Agrégats](metrics.json).