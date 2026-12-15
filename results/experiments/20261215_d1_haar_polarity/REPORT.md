# J+1 · Les accélérations par échelle ne corrigent pas TWIN

Protocole avant essai : `07ffa80bd0683778d5e423a4cc8683b0a8829ca4`. 1 093 origines TRAIN, 366 et 364 en MONITOR, 100 % couvertes. TWIN et seuil inchangés. Tous les bras ajustés utilisent exactement ces origines. Réserve fermée.

| Bras | 2020 | 2021 | Brier 2020 / 2021 |
|---|---:|---:|---:|
| TWIN | 56,70 % | 55,84 % | 0,242934 / 0,249992 |
| Base (quatre blocs) | 55,93 % | 53,88 % | 0,243369 / 0,249844 |
| Détails emboîtés | 56,25 % | 53,37 % | 0,243581 / 0,249975 |
| Détails permutés | 54,16 % | 52,20 % | 0,243485 / 0,250103 |
| Asymétrie sans emboîtement | 54,45 % | 53,35 % | 0,244154 / 0,250690 |

Le vrai ordre bat la permutation fixée sur les deux lots, mais pas TWIN, ni la base ajustée en 2021. Détails contre TWIN : 8 corrections/11 dommages en 2020 (IC apparié mensuel à 95 % −3,72 à +3,04 pp) et 9/18 en 2021 (−6,17 à +0,27 pp). Ce test ne permet pas de retenir le signal; ne pas retoucher les échelles sur ces mêmes lots. Un seul témoin permuté ne permet pas de conclure à un effet spécifique de la hiérarchie. La statistique à l'échelle 16 résume les moitiés : ce n'est pas quatre sources indépendantes.

Rejeu CPU mono-thread : `python check.py <racine-des-séries-Bitstamp> <prédictions-TWIN-gelées.npz> ../20261215_h1_cross_venue_close_shape/check.py`. Empreintes vérifiées par le code; Bitstamp M1 agrégé à heure complète, données traversant t absentes de l'encodage. Fixtures : collision base et histogramme, mutation à t, lacune; précontrôle UTC D1 réussi. [Sortie agrégée](metrics.json), [code](check.py). Aucun cours ni résultat par cas publié.