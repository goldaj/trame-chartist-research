# GRAM D1 · Comparaisons ordinales traversant deux moitiés d’un mot

**Résultat négatif.** La comparaison de tous les rangs entre deux groupes successifs de quatre rendements ne fournit pas de gain robuste. Elle révèle en revanche une équivalence exacte du décodeur avec l'ordre inversé, importante pour qualifier les témoins.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](results.json) · [Parent](../20261230_gram_d1_return_visibility_graph/REPORT.md). Préenregistrement `0b09ddfeb7e2d92b5c281f5ed4aeb52838a7eed1`, code relu sur ce commit avant calcul. 12/12 BA des témoins parents exactes. 6 561 mots synthétiques, distincts SIGNED/ABS sur 4 548, SIGNED/REV sur 5 742, SIGNED/INTERLEAVED sur 4 790. Invariance affine positive, permutation interne des moitiés, bin symétrique et échange vérifiés ; 116 tests préfixes. Deux exécutions V8 indépendantes identiques 9509/9516 ms, FNV64 agrégats `435b0e0800293f51`. 60 scores nouveaux dont témoins, 72 évaluations/rejeux.

| Bras 2020–21 | BA % | Borne gain LAST (pt) | Borne gain COUNT (pt) | Double appui /731 | Plafond double appui % |
|---|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — |
| COUNT8 | 52,992 | — | — | — | — |
| CROSS-SIGNED | 53,023 | -7,725 | -3,424 | 731 | 57,362 |
| CROSS-ABS | 51,028 | -10,268 | -5,773 | 731 | 58,186 |
| CROSS-SIGN | 49,391 | -11,891 | -6,744 | 708 | 57,781 |
| CROSS-REV | 53,023 | -7,725 | -3,424 | 731 | 57,362 |
| CROSS-ROT | 54,748 | -4,898 | -2,456 | 731 | 57,362 |
| CROSS-LAG7 | 51,681 | -10,456 | -6,185 | 731 | 57,843 |
| CROSS-INTERLEAVED | 50,436 | -11,186 | -6,611 | 731 | 57,362 |
| PAIRED | 47,875 | -14,315 | -9,262 | 731 | 57,362 |
| HALF-NET | 50,651 | -10,258 | -6,161 | 731 | 57,362 |
| RANK-LAST | 53,707 | -6,553 | -2,514 | 726 | 57,681 |

- CROSS-SIGNED 53,023 % vs LAST 57,362 %, 138 réparations et 162 dommages (classe 0 : 46R/100D ; classe 1 : 92R/62D). 541/731 codes différents du rang terminal, mais baisse de BA. Aucun problème de double appui (731/731). La rotation gagne nominalement 1,726 point contre le candidat, sans transport établi.
- **REV est un alias exact** : 623/731 codes bruts changent dans la dernière fenêtre, mais zéro décision différente dans les six fenêtres. Si s est le dernier signe original et b la classe ordinale, inversion donne 5s+4−b ; c'est une permutation bijective des étiquettes. Le décodeur par fréquences à lissage uniforme et le repli LAST sont équivariants à cette permutation. Il ne faut donc pas compter REV comme une validation indépendante de l'ordre. Les permutations INTERLEAVED et ROT ne se réduisent pas à cette permutation fixe.
- Le seul bras aux deux bornes positives est le témoin décalé CROSS-LAG7 en 2019 : 57,618 %, borne absolue 54,085 %, bornes gains +2,076 LAST/+3,134 COUNT, puis 51,681 % en 2020–21. Il ne confirme pas la localisation de la frontière temporelle étudiée.
- Plafond maximal 60,314 % pour INTERLEAVED 2015, score réel 44,296 %, 365/365 double appui. Récent maximum 58,186 % pour ABS. Le plafond rétrospectif n'est pas une prédiction ni une borne de confiance ; il utilise les cibles observées. 8/60 bornes positives LAST, 3/60 COUNT, une simultanée (témoin décalé), zéro BA ≥60 %. Aucun candidat promu, réserve fermée, pas de retune.
