# H1-142 · DIEDRE
**Le token distingue l’ordre, mais ne prédit pas mieux.** Dans la fixture, les mêmes variations dans un autre ordre donnent la même clôture et le même témoin commutatif, mais une action différente sur le cercle. Sur les **43 800 origines BTC**, DIEDRE atteint **55,670 % contre 55,714 %** pour CUT (−0,044 point ; IC apparié mensuel 95 % [−0,170 ; +0,079]). La lecture en ordre inversé fait légèrement mieux que la lecture chronologique. Rien ne justifie de retenir cette variante.

| Version | Précision équilibrée | Brier |
|---|---:|---:|
| CUT seul | 55,714 % | 0,245642 |
| CUT + DIEDRE chronologique | 55,670 % | 0,245671 |
| CUT + DIEDRE en ordre inversé sur le passé | 55,738 % | 0,245651 |
| CUT + composition commutative | 55,592 % | 0,245666 |
| CUT + rang terminal et signes usuels | 55,633 % | 0,245622 |

Chaque fenêtre réalise 14 états ; les deux fenêtres ensemble ont 77 états distincts, lus sous forme de six valeurs. Les rendements logarithmiques en bps sont arrondis à dix décimales pour neutraliser les différences d'arrondi flottant à amplitude égale. Le contrôle inversé relit le passé à l'envers sans lire le futur. Aucun gain apparié établi contre un témoin. Le test ne condamne pas toutes les grammaires non commutatives, mais ne donne pas de raison de dépenser plus de calcul sur cette version avant d'explorer une autre famille.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_142_DIEDRE.md) · [Code](../../../research/s3r_exotic/diedre.py) · [Métriques et provenance](metrics.json). Témoin CUT reproduit octet à octet, fixtures de causalité et d’échelle passées ; deux exécutions identiques octet à octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.diedre --manifest input-manifest.json --out exotic142`. Aucune réserve 2022–26 consultée.
