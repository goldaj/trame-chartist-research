# H1-518 ATLASBRIDGE
Un seul token assemble rythme, découpage adaptatif, transactions Binance et Brent–WTI **avant** le décodage. Ce n'est pas un vote entre prédictions ni la fusion de toutes les idées testées. [Protocole](PROTOCOL.md) gelé avant calcul (`01f8ab8`). 43 800 origines, 37 072 admissibles, 36 084 ajustables, 1 052 cotations pétrole conjointes distinctes ; source macro rétrospective, pas de preuve de première réception. Le décalage d'un jour change au moins un produit dans 34 457 fenêtres ajustables (95,49 %). Les six produits courants changent 171 décisions par rapport à la concaténation simple.

| Lecture | Exactitude équilibrée | Brier |
|---|---:|---:|
| 27 champs + 6 produits synchrones | 55,633 % | 0,245557 |
| Même token et produits décalés | 55,675 % | 0,245537 |
| 27 champs, sans interactions | 55,659 % | 0,245552 |
| 26 champs, sans pétrole ni interactions | 55,677 % | 0,245559 |
| CUT | 55,714 % | 0,245642 |

Écart face à CUT −0,081 point (IC apparié mensuel 95 % [−0,246 ; +0,075]), et −0,025 point face à l'additif [−0,078 ; +0,024]. Aucun avantage établi pour cette fusion à quatre familles. 60 % non atteint, aucun accès réserve.

[Code](../../../research/token_grammar/atlasbridge_h1.py), [métriques et empreintes des modules](metrics.json). Fixtures des quatre modules et de l'interaction ; deux exécutions CPU, fichiers de résultats et prévisions locales identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.atlasbridge_h1 exotic518/a
```
