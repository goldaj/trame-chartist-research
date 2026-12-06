# H1-99 · TESSERACT

**54,592 % à 4 096 mots possibles contre 55,714 % pour CUT**. Une table de fréquence emboîtée ne fait pas mieux qu'un décodeur continu ni qu'un lexique plus petit sur les mêmes quatre rangs. Même 43 800 origines, cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT | 55,714 % | 0,245642 |
| Ridge sur les quatre rangs seuls | 54,704 % | 0,246918 |
| 16 mots possibles | 54,701 % | 0,247496 |
| 256 mots possibles | 54,636 % | 0,247372 |
| 4 096 mots possibles | 54,592 % | 0,248085 |
| 4 096 mots, labels TRAIN décalés | 47,829 % | 0,251534 |

4096 – CUT : −1,122 point, IC mensuel apparié 95 % −1,603 à −0,652 point (0/5 années). 4096 – 16 : −0,109 point (−0,425 à +0,217; 3/5). 4096 – 256 : −0,044 point (−0,363 à +0,269; 3/5). Le vrai alignement temporel bat le témoin décalé dans les cinq années, mais ce témoin n’est pas un monde nul aléatoire : sa direction ne doit pas être inversée au vu du score. 

Le vocabulaire théorique de 4 096 mots occupe en réalité **217 à 243 mots par pli TRAIN** (5,3 à 5,9 %). En test, 43 795 observations ont un mot rencontré au moins cinq fois dans TRAIN, 4 seulement deux à quatre fois, 1 avec mot inédit. Même sans problème majeur de couverture, la composante de fréquence n’exploite pas assez bien les quatre rangs pour battre CUT. 60 % non atteint.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_99_TESSERACT.md) : `6e5b72a17f5c870aa1bf06cbb8947e34ed11b8f9`. Tests synthétiques : emboîtement, mots inédits, égalités et aucun calibrage sur labels futurs. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.tesseract --manifest input-manifest.json --out exotic99`. Aucun prix ou cas unitaire publié.

**Suite** : publier un point de synthèse comparatif des cent cycles H1 et des pistes D1 en cours. Distinguer simplement capacité théorique, occupation effective et gain prédictif, puis tester une correction de résidus par états emboîtés plutôt que substituer un tableau de fréquences à CUT.
