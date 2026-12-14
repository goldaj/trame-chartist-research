# H+1 · À frontière commune, ni pile ni file ne battent CUT

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 2 236/2 137 émissions lorsque le contenu ferme ; 714/682 pile seule et 660/651 file seule. Les vecteurs ne sont donc pas équivalents, même au même front.

| TRAIN 2017–19, BA | 2020 (8 760) | 2021 (8 759) |
|---|---:|---:|
| CUT local | **56,819 %** | **53,813 %** |
| Pile | 56,798 % | 53,676 % |
| File | 56,628 % | 53,688 % |
| Signe final | 56,819 % | 53,666 % |
| Somme demi-mot non nulle | 56,793 % | 53,669 % |
| Durée | 56,661 % | 53,692 % |

Pile : 5 réparations / 7 dommages, puis 5 / 17 ; borne basse −0,076 et −0,229 point. TRAIN 2020 seul : 53,779 % contre 53,813 % pour CUT en 2021. Pas de promotion. Ici seul le **contenu du token** change entre les bras, pas la frontière ; cela ne tranche pas un essai à fronts pile et file réellement indépendants. Les tests de préfixe et d’horloge UTC ont réussi. Lancer `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 CUT_NPZ`. Aucun prix, cas individuel ni réserve.
