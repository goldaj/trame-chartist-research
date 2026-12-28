# Plafond empirique mot8 J+1 : rareté et null conditionnel

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/451212fc0d65698eac36be9d4179545f0eb65878/research/glass_ceiling/20261228_d1_direct_boolean_train_null/PROTOCOL.md). 6 400 tables exhaustives, 132 000 contrôles de conservation des groupes, 12 000 tirages de diagnostic. Les maxima TRAIN reproduisent ceux du lot direct. Aucun TEST recalculé.

| Fin TRAIN | Cas | Mots observés / rares ≤5 | Gain maximum sur LAST (pp) | PERM médiane / q95 | ROT médiane / q95 | Frac. ≥observé PERM / ROT |
|---|---:|---|---:|---:|---:|---:|
| 2014 | 1085 | 250/ 183 | 18,093 | 17,456 / 18,915 | 17,704 / 19,888 | 24,100 % / 34,800 % |
| 2015 | 1450 | 256/ 137 | 17,101 | 16,302 / 17,611 | 16,535 / 18,505 | 15,500 % / 27,900 % |
| 2016 | 1816 | 256/ 85 | 15,435 | 14,033 / 15,217 | 14,111 / 15,760 | 2,600 % / 8,300 % |
| 2017 | 2181 | 256/ 54 | 14,990 | 13,527 / 14,536 | 13,617 / 15,107 | 1,100 % / 6,100 % |
| 2018 | 2546 | 256/ 28 | 12,992 | 11,823 / 12,749 | 11,978 / 13,456 | 1,900 % / 10,300 % |
| 2019 | 2911 | 256/ 22 | 12,460 | 10,974 / 11,942 | 11,117 / 12,338 | 0,500 % / 3,500 % |

**Lecture :** sur le TRAIN fin2019, le plafond observé de 63,236 % contre LAST50,775 % donne +12,460 points. Même une permutation qui maintient les nombres par année et dernier signe obtient un gain médian de +10,974 points ; rotation conditionnelle +11,117, soit environ 88–89 % de l'écart observé. Il reste un excès descriptif (0,5 % des permutations et 3,5 % des rotations dépassent l'observé), mais la rotation ne dépasse son q95 que dans une des six fenêtres observées. Les menus TRAIN se chevauchent. Les nulls ne préservent pas le processus des retours ni l'identité entre label précédent et entrée suivante ; **ce ne sont pas des p-values valides du marché**. La baisse de rareté (183→22 mots de ≤5 occurrences) coïncide avec la baisse du maximum apparent. Ce diagnostic ne prouve pas une causalité et ne mesure aucune performance indépendante. Le test direct déjà terminé donne MAX8 49,830 % contre LAST57,362 en 2020/21 ; pas de nouvelle recherche de seuil sur ces dates. 

[Code](run.js) · [Agrégats](metrics.json), exécutés sur copie tronquée et vérifiée. Aucune réserve ni prix, poids ou vecteurs publiés.
