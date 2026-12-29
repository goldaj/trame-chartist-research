# J+1 · Le dernier côté resynchronisé ne change pas les décisions récentes à poids identiques

[Protocole avant score](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 65 538 fixtures et 116 tests de préfixe ; deux replays identiques (3,685 et 3,709 s). Quatre familles × six fenêtres = 24 scores ; six plafonds optimistes distincts.

| Fenêtre | Origines | Masque éligible et supporté | LAST | REAL | MASK | INVERT | Oracle masque |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 7/7 | 44,059 | 44,059 | 44,059 | 44,341 | 45,937 |
| 2016 | 366 | 28/28 | 46,932 | 46,548 | 46,932 | 47,262 | 51,163 |
| 2017 | 365 | 41/41 | 53,403 | 51,806 | 52,759 | 52,144 | 57,826 |
| 2018 | 365 | 11/11 | 55,632 | 55,384 | 55,384 | 55,384 | 57,534 |
| 2019 | 365 | 39/39 | 48,995 | 48,547 | 48,547 | 48,547 | 55,044 |
| 2020–2021 | 731 | 46/46 | 57,362 | 56,967 | 56,967 | 56,967 | 60,120 |

**Comparaison principale : mêmes poids, même table.** REAL ne bat MASK dans aucune fenêtre. En 2016, REAL a 4 réparations et 7 dégradations vs MASK (−0,385 pp) ; en 2017, 4 et 10 (−0,953 pp). En 2015, 2018, 2019 et 2020–21, les décisions REAL et MASK sont strictement identiques. INVERT et REAL sont aussi identiques en 2018, 2019 et 2020–21. Cela n'impose pas l'égalité des probabilités ou du Brier ; voir agrégats. Dans la dernière fenêtre, REAL/MASK/INVERT produisent chacun 21 mêmes bascules vs LAST, 10 réparations et 11 dégradations, BA 56,967 % contre 57,362 % ; borne basse appariée -1,199 pp. Le support TRAIN est non nul pour les trois lectures sur 46/46 cas éligibles, donc le résultat n'est pas dû à un repli pour token absent.

Le masque recent offre un oracle de 60,120 %, presque juste suffisant pour 60 %. Il faudrait environ 95,661 % de sa masse d'erreurs accessible, sans aucun dommage, ce que le modèle ne réalise pas. Le plafond ne vaut que pour ce masque, pas une grammaire générale.

**Décision :** garder le dernier côté et l'incertitude distincts pour la justesse de la représentation, pas promouvoir ce routeur. Le masque et l'inversion modifient le contenu à table fixe ; ils ne changent pas la trajectoire causale des signaux. Une nouvelle piste doit apporter un discriminateur de réparation hors période plutôt que retuner le lissage sur les mêmes jours. Réserve fermée ; aucun prix ou choix par origine publié.
