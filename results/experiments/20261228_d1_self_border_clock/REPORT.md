# Grammaire d'autorépétition : le bord du mot change les frontières, pas la fiabilité du sens

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json)

Un bord non chevauchant est un préfixe égal au suffixe, de deux lettres au moins. Fermeture à la première égalité admissible ou au plafond 8. Aucun rappel du mot précédent : le mot courant détermine sa frontière. Les témoins miroir et antipode testent d'autres fermetures avec exactement le même contenu décodé. CLOCK-LAG déplace le calendrier BORDER d'un jour, en recalculant le contenu frais, TOKEN-LAG retarde le contenu lui-même.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020/21 | Borne basse vs LAST, 2020/21 (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 53,068 | 46,597 | 44,368 | 51,005 | 57,362 | 0,000 |
| AGE | 48,980 | 54,789 | 47,995 | 51,425 | 53,268 | 51,919 | -9,100 |
| LENGTH | 42,845 | 49,313 | 49,053 | 50,155 | 49,827 | 50,102 | -10,383 |
| EMIT | 57,022 | 50,220 | 54,465 | 52,580 | 52,720 | 52,713 | -8,117 |
| BORDER | 50,240 | 49,991 | 51,314 | 51,152 | 51,506 | 50,795 | -9,701 |
| MIRROR | 54,046 | 49,222 | 48,795 | 53,561 | 53,548 | 52,928 | -7,990 |
| ANTI | 47,315 | 45,504 | 50,361 | 48,886 | 51,038 | 50,501 | -11,042 |
| FIX4 | 51,719 | 51,071 | 43,651 | 52,802 | 52,434 | 51,497 | -9,966 |
| CLOCK-LAG | 49,641 | 49,139 | 54,509 | 47,768 | 49,727 | 49,245 | -11,505 |
| TOKEN-LAG | 51,537 | 48,297 | 49,195 | 51,089 | 52,252 | 49,459 | -12,150 |

Sur 731 jours récents, BORDER émet 130 mots, dont 112 fermetures selon le critère, contre 120/96 MIRROR, 125/96 ANTI, 182 FIX4. CLOCK-LAG émet 130 mots ; sur la série, 614 paires de frontières décalées à durée exactement égale. BORDER diffère de CLOCK-LAG sur 490 entrées, mais ne gagne que 1,551 pp (borne −2,072). Il perd 6,567 pp contre LAST, 47 réponses nettes. MIRROR est le meilleur score enrichi récent (52,928 %), inférieur à LAST 57,362 %, borne −7,990 pp. EMIT 2015 atteint 57,022 % contre LAST 44,059 %, borne positive, puis 52,713 % contre 57,362 % en 2020/21. Pas de transport ; l'écart de 2015 ne qualifie pas la règle de fermeture, puisque EMIT ne conserve que le contenu du dernier token.

6 561 mots synthétiques, 32 805 exécutions de parseur, 262 440 contrôles de préfixe et 614 couples de durées historiques vérifiés. Deux exécutions identiques ; amorce commune, données et cibles pré-2022 exclusivement, aucun prix ou vecteur de prédictions publié. 60 évaluations, pas 60 grammaires uniques. Réserve fermée ; aucun retuning ni promotion. Scores témoins locaux, non appariés à TWIN.
